# Black Eye Cameras V2: capability inventory (from source)

- Date: 2026-11-30. Read-only research. Nothing in the editor was started, compiled, saved or changed.
- Plugin root (`BE/` below): `C:\Users\berat\Documents\Unreal Projects\sphirus_UE59\Plugins\Marketplace\Black_Eye`
- `BE/Black_Eye.uplugin`: VersionName **2.0.7**, EngineVersion `5.9.0` (local 5.9 build of the 5.8 Fab plugin), `Installed: true`. Modules: `Black_Eye` (Runtime, Default) and `Black_Eye_Editor` (Editor, PostEngineInit). Plugin dependencies: EnhancedInput, LevelSequenceEditor, ActorSequence, CineCameraSceneCapture. Runtime public dependencies (`Source/Black_Eye/Black_Eye.Build.cs`): CinematicCamera, EnhancedInput, GameplayTags. Sequencer, LevelSequence and MovieScene are linked only in editor builds.
- Docs inside the plugin: `BE/README.txt` (links to an online Google Doc manual, not read here), `BE/CHANGELOG.md` (81 KB, 2.0.7 dated 2026-08-20), `BE/Resources/ManagePanelData.json` (setup-wizard strings). There is no offline manual.
- Freshness: all facts come from source and asset files on disk as of 2026-11-30. What the project currently uses (for example which PlayerCameraManager is active) was **not** checked.
- Header paths below are relative to `BE/Source/Black_Eye/Public/` unless marked `Private/`.

## 0. Architecture in one paragraph
A Black Eye (BE) camera is an **actor** (`ABlackEyeCineCameraActorBase : ACineCameraActor`) that owns two non-ticking components: a **Follow** component, which moves the actor (the camera mount), and a **LookAt** component, which rotates the camera component and sets its FOV and focus. The actor's own `Tick` drives both (`TG_PostPhysics`, `bHighPriority`), in this order: `Follow->TickFollow` then `LookAt->TickLookAt` (`Private/Actors/BlackEyeCineCameraActorBase.cpp` Tick). An optional `ABlackEyeCameraManager : APlayerCameraManager` adds a ref-counted **priority stack**, a **blend list** data asset, and **composition-aware multi-blend** between view targets. A view target can be any actor, including non-BE actors through `CalcCamera`. The Follow, LookAt and Collider components assume their owner is an `ABlackEyeCineCameraActorBase`: they use `Cast`/`CastChecked` to the owner with no fallback. **They cannot be put on a pawn as a replacement for a SpringArm.**

## 1. Camera Manager: YES
- Class `ABlackEyeCameraManager` (`CameraManager/BlackEyeCameraManager.h`): `UCLASS(MinimalAPI, notplaceable, transient, BlueprintType)`, implements `ISupportsPriorityStack`. A BP subclass is possible; the demo has `/Black_Eye/Demos/Shared/Blueprints/BP_BlackEye_Example_ThirdPerson_CamManager`.
- Properties:
  - `MaximumInFlightBlends` (1..10, default 4)
  - `PriorityStack` (`UBlackEyeCameraPriorityStack*`, VisibleAnywhere)
  - `PlayerCamera` (`FBlackEyeSpawnableCameraContainer`; **default CameraClass = `ABlackEye_ThirdPerson_Gameplay`**, an orbit camera that is spawned automatically)
  - `AdditionalCameras` (TArray)
- BP functions:
  - `GetPlayerCamera()`, `GetAdditionalCamera(int)`
  - Exec (non-shipping only): `AddBlackEyeCameraToStack(FString Tag)`, `RemoveBlackEyeCameraFromStack(FString Tag)`
  - C++ only: `GetCachedLookAtState()`
- `InitializeFor(PC)`:
  - `ensureMsgf(!PC->bAutoManageActiveCameraTarget)`. **The PlayerController must have `bAutoManageActiveCameraTarget = false`.** `ABlackEyeDefaultPlayerController` (`PlayerControllers/BlackEyeDefaultPlayerController.h`) sets this and also sets `PlayerCameraManagerClass = ABlackEyeCameraManager`.
  - Spawns `PlayerCamera` at the pawn transform and pushes it onto the stack. AdditionalCameras are spawned but **not** pushed.
  - Binds `PCOwner->OnPossessedPawnChanged`, which re-targets the spawned cameras and re-binds orbit input.
  - Returns early on a dedicated server and for non-authority roles.
- `SetViewTarget` override:
  - BlendTime <= 0: hard cut, which clears all blends and calls `SetGameCameraCutThisFrame`.
  - Otherwise: appends an `FBlackEyeBlend{From,To,Params,StartedAt=World->TimeSeconds}`. When the list is full, the oldest blend is dropped with a warning, which causes a jump.
  - Calls `EndViewTarget`/`BecomeViewTarget` immediately and broadcasts `FGameDelegates::GetViewTargetChangedDelegate`.
- `DoUpdateCamera` override (**see the gotchas below**):
  - Copies only the color-scale and fade parts of the base implementation.
  - While blending: lerps mount location and rotation between From and To, blends `FBlackEyeLookAtState` (screen position, dead zone, plate/pedestal, damping; FOV lerped in log space; focus), re-runs `FBlackEyeLookUtils::IteratePointing` on the blended state, then `FillCameraCache`.
  - Not blending: `ViewTarget.Target->CalcCamera()` then `FillCameraCache`.
  - Then, if the active BE camera has `bSetControlRotation`, calls `PCOwner->SetControlRotation(view rotation)`.
- Gotchas (verified by grep over the whole plugin source):
  - **`ApplyCameraModifiers` / `UCameraModifier` / camera-shake code never appear**. `DoUpdateCamera` never calls `Super::DoUpdateCamera`, `UpdateViewTarget` or `BlueprintUpdateCamera`.
    - Inference from the engine base class (not tested): PCM-level `StartCameraShake`, `UCameraModifier`s, lens effects and the BP `BlueprintUpdateCamera` hook do not affect the final view while this PCM is active.
    - Plugin-internal `FBlackEyeCamera*Modifier` structs are something else entirely (see section 6).
  - Blend timing uses `World->TimeSeconds`, so it is dilated and pauses with the game, while camera actors can ignore dilation through `bIgnoreTimeDilation`.
  - `AllowPhotographyMode()` returns false.
  - The PCM actor transform is not moved, because the base `UpdateViewTarget` is skipped. Use `GetCameraCacheView()`/`GetCameraLocation()`.
  - With the default `PlayerCamera` class, the manager **spawns its own orbit camera** and makes it the view target. Set `PlayerCamera.CameraClass = None` to stop this. Then nothing sets a view target automatically, because auto-manage is off.

### Priority stack (`CameraManager/BlackEyeCameraPriorityStack.h`, `Private/.../BlackEyeCameraPriorityStack.cpp`)
- `UBlackEyeCameraPriorityStack : UActorComponent` (NotPlaceable, no tick). Property `BlendList` (`UBlackEyeCameraBlendList*`). If it is null at BeginPlay, an empty list is created (default blend 1.0 s EaseInOut exp 2, hold 0.1 s).
- `AddCameraToStack`/`RemoveCameraFromStack(TWeakObjectPtr<AActor>)`:
  - They are **ref-counted** and **deferred to the next tick** (`SetTimerForNextTick`).
  - The first camera on an empty stack is set immediately with a cut.
  - The actor must implement `ICameraWithTagAndPriority`; otherwise the add is ignored with a warning.
- Sorting: inserted by priority, descending; a new camera wins ties (`CompareCameras`: `APriority >= BPriority`).
  - **The order is computed only on insert.** Changing `Priority` on a camera already in the stack does not re-sort it.
- When the top changes, it calls `CamManager->SetViewTarget(top, params from BlendList)`, then starts a timer for `HoldTime`, during which further changes are batched.
- BP entry points (`BlackEyeCameraSubsystem.h`, `UBlackEyeCameraSubsystem : UTickableWorldSubsystem`):
  - `AddCameraToStack(AActor*)`, `RemoveCameraFromStack(AActor*)`
  - `AddCameraToStackWithTag(FGameplayTag)`, `RemoveCameraFromStackWithTag(FGameplayTag)`
  - `Register Camera Actor` / `Unregister Camera Actor` (BP-callable private functions)
  - Tag lookup uses exact match on registered actors (`GetCamerasMatchingTag`).
- `ABlackEyeTriggerVolume` (`Actors/Helpers/BlackEyeTriggerVolume.h`, `: ATriggerVolume`):
  - `CameraTag` or `CameraReference` (soft ptr).
  - `OnVolumeEnter` / `OnVolumeLeave` take an `EVolumeStackCommand` (`VSC_Nothing`/`VSC_AddToStack`/`VSC_RemoveFromStack`).
  - Overlap-driven.
- Interfaces:
  - `ICameraWithTagAndPriority` (`Interfaces/CameraWithTagAndPriority.h`, `Blueprintable`): `GetCameraPriority()`, `GetCameraTag()`, `RegisterWithBlackEyeSubsystem()`, `UnregisterWithBlackEyeSubsystem()` (all BlueprintNativeEvent).
    - The changelog for 2.0.7 says "ANY actor" can join the stack through this interface.
    - **Gotcha:** the default `Register/Unregister_Implementation` does `Cast<ACameraActor>(this)` with an `ensure`. A non-camera actor (for example the pawn) must override these or register through the subsystem BP function.
  - `ISupportsPriorityStack` (C++ only, implemented by the PCM).
  - `INeedsViewTargetChange` (C++, `OnBecomeViewTarget`/`OnEndViewTarget` forwarded to components).

## 2. Gameplay camera setups / camera actors: YES (actors; there is no "setup" asset type)
| Class (header) | Follow component | Purpose / defaults |
|---|---|---|
| `ABlackEyeCineCameraActorBase` (Abstract, `Actors/BlackEyeCineCameraActorBase.h`) | `UBlackEyeFollowComponentBase` | See the property list after this table |
| `ABlackEyeCineCameraActor` "Black Eye Camera" (`Actors/BlackEyeCineCameraActor.h`) | `UBlackEyeFollowComponent` | General follow + look camera |
| `ABlackEyeOrbitCineCameraActor` "Black Eye Orbit Camera" (`Actors/Gameplay/BlackEyeOrbitCineCameraActor.h`) | `UBlackEyeOrbitFollowComponent` + `UBlackEyeColliderComponent Collider` | Third-person orbit, Enhanced Input |
| `ABlackEye_ThirdPerson_Gameplay` (`Actors/Gameplay/BlackEye_ThirdPerson_Gameplay.h`) | orbit | Empty subclass. It is the default class of `PlayerCamera` |
| `ABlackEye_TopDown_Gameplay` | follow | FollowOffset (-600,0,600), FRM_Heading, FMPM_Fixed |
| `ABlackEye_Driving_Gameplay` | follow | driving preset |
| `ABlackEyeCrossCineCameraActor` "Black Eye Cross Camera" | `UBlackEyePerpendicularFollowComponent` | Two-group, perpendicular "over the shoulder / dialogue" camera |
| `ABlackEyeShotListCineCameraActor` "Black Eye Shot List" | none (hides Look/Follow) | Timed blend sequence or "Cloud" (raycast-selected best shot) over `TArray<FBlackEyeShotListCineCamActorEntry>` |

Properties of `ABlackEyeCineCameraActorBase`:
- Interfaces: `ICameraWithTagAndPriority`.
- `bIgnoreTimeDilation`, `bSetControlRotation` (**default true**), `AutoAssignTargetsForPlayer`, `bSetPawnAsLookAt`, `bSetPawnAsFollow`.
- `PriorityStackTag` (FGameplayTag), `Priority` (int).
- `LinkedCamera` (editor-only; bakes the result to a CineCameraActor for Sequencer recording).
- `Follow`, `LookAt`.
- BP functions: `SnapComponentsToTargetsNextFrame()`, `SnapComponentsToTargetsNow()`, `DisableAllModifiers()`.
- C++ virtuals: `NotifyCameraComponentTeleported`, `GetCameraMountComponent()` (RootComponent).
- BeginPlay: registers with the subsystem, auto-assigns the pawn, pushes itself onto the stack if `AutoActivateForPlayer` is set, then snaps.
- Default rig: `CameraPlateDistance` 30, `CameraPedestalHeight` 20, look damping yaw 0.3 / pitch 0.25, filmback 36.7x20.64.

Other pieces:
- Spawn definitions: `FBlackEyeSpawnableCameraContainer { CameraClass, SpawnSettings }` and `FBlackEyeCameraSpawnSettings` (`Data/BlackEyeCameraSpawnSettings.h`).
  - Follow target / LookAt targets by `ECameraSpawnTargetActor` (None / LocalPlayer / ActorByTag / Custom via `UBlackEyeCustomFindActor` data asset, C++ `GetActorForCamera`).
  - Optional overrides: priority, tag, follow offset, follow damping, screen position, dead zone, composition damping, orbit radius, pitch min/max, look actions, input scales, and the orbit curves.
- "Virtual cameras" in the Cinemachine sense do **not** exist as a separate concept. Every camera is a real `ACineCameraActor` that ticks all the time, even when it is not the view target. Cost scales with the number of placed cameras.
- `ABlackEyeMoviePipelineGameMode` (`GameModes/BlackEyeMoviePipelineGameMode.h`): simplified game mode for MRQ renders through the BE manager.
- Legacy V1 classes are under `Actors/Old/*`, `Components/Old/*` (all `Deprecated_*`, kept through CoreRedirects in `BE/Config/DefaultBlack_Eye.ini`).
  - Every BP under `/Black_Eye/Cameras/**` is either a V1 `DEPRECATED_*` BP or an ObjectRedirector to one.
  - **V2 cameras have no BP assets. You place or subclass the native classes.**

## 3. Blend Lists: YES (data asset)
- `UBlackEyeCameraBlendList : UPrimaryDataAsset` (`Data/BlackEyeCameraBlendList.h`):
  - `DefaultCameraBlend`
  - `TMap<FGameplayTag, FBlendToList> Blends` (from-tag, then a list of `FBlendToTarget{DestinationCameraTag + definition}`)
  - `ToAnyBlends` ("From this camera")
  - `FromAnyBlends` ("To this camera")
- `FCameraBlendDefinition { BlendTime (s, default 1.0), HoldTime (s, 0.1), BlendFunction (engine EViewTargetBlendFunction, EaseInOut), BlendExponent (2) }`.
- Lookup precedence (`GetBlendDefinitionFromCameras`): explicit from→to, then wildcard from-outgoing→any, then any→incoming, then default. Tag match is `MatchesTag`, so parent tags match.
- **There are no custom curve assets.** Only the engine's `EViewTargetBlendFunction` (Linear/Cubic/EaseIn/EaseOut/EaseInOut/PreBlended) with an exponent, evaluated by `FBlackEyeUtilities::GetBlendAlpha`.
- Blend lists apply only to stack-driven transitions. A direct `SetViewTargetWithBlend` uses the caller's params.
- Assets: `/Black_Eye/Data/DA_BlackEye_BlendList_Default`, `/Black_Eye/Demos/Shared/Data/DA_BlackEye_Gameplay_Example_Blend_List`. The demo blend list references these tags: `BlackEyeExamples.*`, Cloud, CutCorridor*, Death, Default, DistantCube, Inside, InsideLookUp, SecurityCam, Selfie, Sprinting, TightSpace. All tags are in `BE/Config/Tags/Black_EyeTags.ini`.

## 4. Black Eye Orbit: YES
- Actor `ABlackEyeOrbitCineCameraActor`:
  - `LookActions` (TArray<UInputAction>; multiple allowed since 2.0.7), `PitchInputSpeedScale` (default 1.8), `HeadingInputSpeedScale` (2.5), `Collider`.
  - BP function `GetBlackEyeOrbitFollowComponent()`.
  - Overridable (BlueprintNativeEvent): `BindPlayerInput(APawn*)`, `UnbindPlayerInput(APawn*)`.
  - Default input binding: binds `ETriggerEvent::Triggered` on the **pawn's `UEnhancedInputComponent`**, when the camera becomes view target or on re-possess. It logs an error if the input component is not Enhanced Input.
  - `OnLookInputAction`: `AddOrbitInput(X*HeadingScale, Y*PitchScale)`.
- Component `UBlackEyeOrbitFollowComponent` (`Components/BlackEyeOrbitFollowComponent.h`, BlueprintSpawnable but owner must be a BE actor):
  - `Target` (`FBlackEyeSimpleTarget`: Actor, ComponentName, Bone/Socket, bAutoSize)
  - `HeadingMode` / `UpReferenceMode` (`EOrbitReferenceMode`: World / Target / Custom), `CustomUpVector`
  - `OrbitOffset` (FVector), `OrbitRadius` (default 200 in the component, **300 in the actor**)
  - `PitchMin` / `PitchMax` (clamped ±89; defaults -15/70), `PitchCenter` (20), `HeadingCenter` (0)
  - `PitchDamping` (0.2 component / 0.09 actor), `HeadingDamping` (0.05)
  - `DesiredPitch` / `DesiredHeading` (Interp, BP read/write)
  - `bEnableAutoCentering` (true), `CenteringDelay` (2 component / 3 actor), `CenteringSpeed` (2; "about 3x this in seconds")
  - `bMatchIncomingPOVOnBlendToThis` (true: on becoming view target it derives heading and pitch from the previous camera's POV)
- Pitch-driven curves, X = normalised pitch 0..1 between PitchMin and PitchMax:
  - `CustomFollowDamping` (UCurveVector)
  - `CustomScreenComposition` (UCurveVector, sets `LookAt->ScreenPosition`)
  - `CustomDeadZoneSize` (UCurveVector)
  - `CustomLookOffset` (UCurveVector, writes `LookAt->Target_0.Offset`)
  - `CustomViewFoV` (UCurveFloat, calls `CameraComponent->SetFieldOfView`)
  - Each is enabled by its own `bUseCustom*` toggle.
- BP functions: `AddOrbitInput(HeadingDeg, PitchDeg)`, `SetTargetFollowActor(AActor*)`, plus the modifier setters (section 6).
- C++ functions: `GetCurrentHeadingAndPitch()`, `ResetCentering()`, `GetIsCentering()`.
- How the result is built (`Private/Components/BlackEyeOrbitFollowComponent.cpp`, `Private/Components/BlackEyeFollowComponentBase.cpp`):
  - The subject pivot is damped by `FollowDamping` (FVector).
  - Then the arm `Rot(-pitch, heading) * Backward * Radius` + `OrbitOffset` is added **after** damping, undamped (it has its own heading and pitch angle damping).
  - The base class has `FinalOrientationMode = FMPM_Manual`. The camera rotation comes **from the LookAt composition** (orbit actor defaults: ScreenPosition (0.5,0.6), look yaw damping 0, pitch damping 0.02, Target_0 = component "Mesh", bone "root", local offset (0,0,144)).
  - The reference frame uses world forward, so **heading is world-absolute**. `HeadingMode == Target` only adds the subject's yaw to the **recentre goal** (recentres behind the actor's facing, not its velocity).
- Gotchas:
  - `AddOrbitInput` adds degrees per Triggered event **with no DeltaTime**. Gamepad stick speed therefore depends on frame rate unless the Input Action has a time-scaling modifier. Mouse deltas are fine.
  - `CustomFollowDamping` overwrites `FollowDamping` permanently, and `CustomViewFoV` writes the camera FOV every tick. Both fight any other writer.
  - The default LookAt target uses the component name "Mesh" + bone "root". It must be checked against the MetaHuman pawn's component and bone names.
  - With `bSetControlRotation` (default true), the PCM overwrites `ControlRotation` every frame. A pawn's own `AddControllerYaw/PitchInput` then has no lasting effect, and movement code that reads control rotation follows the camera (the demo `ABlackEyeExampleCharacter::Move` relies on this).

## 5. Orbit Collision: YES (orbit only)
- `UBlackEyeColliderComponent` (`Components/BlackEyeColliderComponent.h`; `Private/Components/BlackEyeColliderComponent.cpp`):
  - Properties: `ProbeSize` (16), `ProbeChannel` (ECC_Camera), `FurthestCameraDeflection` (100 cm), `CameraDistanceRestoreTime` (0.5 s; header default 0.3, overridden in init), `bDoCollisionTest`, `bChangeFoVFromDeflectionDistance` + `FoVChangeFromCameraDeflection` (UCurveFloat, X = deflection cm, Y = FOV delta in degrees).
  - Demo curve: `/Black_Eye/Data/FieldOfViewOffsetFromDeflection`.
- Mechanism:
  - Bound at BeginPlay to `Follow->PostProcessTransform`, a C++ delegate that runs after follow damping.
  - Sphere sweep from the damped subject pivot to the desired camera mount position. Only the follow target actor is ignored.
  - Deflection = min(FurthestCameraDeflection, hit-to-camera distance).
  - **Pull-in is instant** (larger deflection is applied immediately). **Release is smoothed** with `SmoothDamp(..., CameraDistanceRestoreTime)` (exponential).
  - While colliding, it stops and resets orbit auto-centering.
- Limits:
  - Works only with `UBlackEyeOrbitFollowComponent` (Cast).
  - The pull-in is capped at 100 cm by default, so the camera can clip if more is needed.
  - The probe goes to the **mount**, not to the lens after plate/pedestal offsets (orbit sets those to 0).
  - There is no predictive or multi-ray whisker probe, no "avoid snapping" pre-emption beyond the smoothed release, and no occlusion (line-of-sight) handling separate from the arm sweep.

## 6. Modifiers: YES, but they are **property overrides**, not `UCameraModifier`
- `Utility/BlackEyeCameraModifier.h`:
  - Structs `FBlackEyeCameraModifier { bIsActive, ApplyMode }`, where `EBlackEyeCameraModifierApplyMode` is `BECMAM_Absolute` ("Set") or `BECMAM_Additive` ("Offset").
  - Typed variants: `FBlackEyeCameraFloatModifier`, `FBlackEyeCameraVector2DModifier`, `FBlackEyeCameraVectorModifier`, `FBlackEyeCameraDampingModifier`. Each has `Evaluate(Out)`.
  - Each modifier comes with three BP functions, `Set<X>ModifierValue` (which also enables it), `Set<X>ModifierMode` and `Toggle<X>Modifier`, plus `DisableAllModifiers()` per component and per actor.
- Complete list of built-in modifier fields:
  - Follow base (`BlackEyeFollowComponentBase.h`): `FollowDampingMod` (Vector), `OrientationDampingMod` (Float).
  - Follow (`BlackEyeFollowComponent.h`): `FollowOffsetMod` (Vector).
  - Orbit (`BlackEyeOrbitFollowComponent.h`): `CenteringDelayMod`, `CenteringSpeedMod`, `OrbitOffsetMod` (default Additive), `OrbitRadiusMod` (default Additive), `PitchCenterMod` (Absolute), `HeadingCenterMod` (Absolute).
  - Perpendicular (`BlackEyePerpendicularFollowComponent.h`): `GroupADampingMod`, `GroupBDampingMod`, `FollowDistanceMod`, `FollowHeightMod`, `FollowHeadingMod`.
  - LookAt (`BlackEyeLookAtComponent.h`): `TargetOffsetMod`, `RollMod`, `CameraPlateDistanceMod`, `CameraPedestalHeightMod`, `DampingMod` (composition damping), `ScreenPositionMod`, `ScreenDeadZoneSizeMod`, `DesiredTargetViewportSizeMod`.
- Limits:
  - A modifier is a single slot per property: no stacking, no priorities, and **no blend-in or blend-out time**. Switching it changes the target value instantly, and the result is smooth only because of the downstream damping.
  - There is **no** FOV modifier slot. FOV can be changed through the C++-only `LookAt->SetFieldOfViewOffset(float)`, the collider deflection curve, the orbit FOV curve, or dynamic FOV.
  - **No `UCameraModifier` subclasses ship with the plugin.**

## 7. Blueprint customization points
- BlueprintNativeEvent:
  - `ABlackEyeOrbitCineCameraActor::BindPlayerInput` / `UnbindPlayerInput`
  - All 4 functions of `ICameraWithTagAndPriority`
- BlueprintImplementableEvent: only `IDeprecatedCameraClass::CanBeReplaced` / `GetReplacementClass` (migration).
- Blueprintable classes:
  - All V2 camera actors
  - `UBlackEyeOrbitFollowComponent`, `UBlackEyeFollowComponent`, `UBlackEyePerpendicularFollowComponent`, `UBlackEyeLookAtComponent`, `UBlackEyeColliderComponent`
  - `ABlackEyeTriggerVolume`
  - `ABlackEyeCameraManager` (BP subclassable through the engine base)
  - `UBlackEyeFollowComponentBase` is `NotBlueprintable`.
- There are **no** BP hooks inside the update loop: no "OnPreFollow", "OnPostLook" or "ModifyView" events.
- Runtime control from BP is limited to:
  - Setting properties (most are `BlueprintReadWrite` + `Interp`)
  - The modifier setters
  - Target setters: `SetLookAtTargetAtIndex`, `SetLookAtActorAtIndex`, `SetLookAtWeightAtIndex`, `SetLookAtOffsetAtIndex`, `ClearTargetAt`, `ClearAllTargets`, `SetFollowTargetAtIndex`, `SetFollowActorOverride`, `SetFollowWeight`, `SetGroupA/B...`
  - Snap requests
  - `AddOrbitInput`
  - Stack add/remove
- C++ virtual extension points: `UBlackEyeFollowComponentBase::GetTargetTransform`, `GetLocalFollowOffset`, `GetFixedExtraOffset`, `PerformAdditionalEasing`, `TickFollow`; `UBlackEyeLookAtComponent::TickLookAt`; `ABlackEyeCineCameraActorBase::GetCameraMountComponent`; `PostProcessTransform` delegate.

## 8. Composition: YES
- `UBlackEyeLookAtComponent` (`Components/BlackEyeLookAtComponent.h`):
  - Screen and offset: `ScreenPosition` (FVector2D; viewport space, (0,0) bottom-left, (1,1) top-right; clamp -0.5..1.5; aspect-independent), `TargetOffset` (Global Offset) + `bOffsetInTargetLocalSpace`.
  - Rig: `Roll` (dutch) + `bLockedToHorizon`, `CameraPlateDistance` / `CameraPedestalHeight` (lens offset from the mount, giving a nodal-style pan pivot).
  - `Damping` (`FBlackEyeCompositionDamping{bLinkDamping, YawDamping, PitchDamping}`, `Utility/BlackEyeCompositionDamping.h`).
  - Focus: `bSetFocusDistance` + `FocusTrackingTarget` + `FocusDistanceOffset`.
  - Lens Pack (editor-only presets): `UBlackEyeLensPack` (`Data/BlackEyeLensPack.h`); assets `/Black_Eye/Data/LensPacks/DA_LensPack_Classic_5`, `DA_LensPack_CompletePrimeSet`, `BP_BEC_15..200_MM`.
- Algorithm (`Private/Utility/BlackEyeLookUtils.cpp` `IteratePointing`):
  - Projects the subject group's centre to the viewport.
  - If the centre is outside the dead-zone box around `ScreenPosition`, it computes the pan delta that brings it to the nearest box edge (or to the exact position if it is behind the lens).
  - It damps yaw and pitch separately and keeps roll.
  - The camera component's world transform is set directly every tick.
- **Rule-of-thirds is not a mechanic.** It is just a ScreenPosition value. The editor panel has composition presets and overlay guides (`BlackEye.ShowCameraGuides`).

## 9. Dead zones / soft zones: PARTIAL
- Dead zone: YES.
  - `ScreenDeadZoneSize` (FVector2D 0..1, centred on ScreenPosition): motion inside it is ignored.
  - Also `ScreenDeadZoneSizeMod` and the orbit `CustomDeadZoneSize` curve.
  - Follow has a spatial dead zone, `FollowDwellRadius` (a sphere around the desired position; `BlackEyeFollowComponentBase.h`).
- Soft zone / hard limit zone: **NO.**
  - There is no outer box beyond which the subject is clamped hard. Outside the dead zone only exponential damping acts, so fast subjects can leave the frame if damping is large.

## 10. Dynamic Zoom / multi-target framing: YES
- LookAt subjects:
  - Up to **15** `FBlackEyeTarget`s (`Target_0..Target_14`).
  - Each has: Actor, ComponentName, Bone/Socket, `bAutoSize` (component bounds) or `BoundingRadius`, `Weight` 0..1, `Offset` + local/world.
  - `TargetCombineMode` (`EViewTargetCombineModes`: `VTCM_First` / `VTCM_AllTargets`).
- Follow subjects:
  - `UBlackEyeFollowComponent` supports up to **6** weighted subjects (`bUseMultipleTargets`).
  - The Cross camera has 4 + 4 subjects in groups A and B.
- Dynamic FOV ("zoom to fit"):
  - Properties: `bDynamicFoV`, `MinFoV` (telephoto limit), `MaxFoV` (wide limit), `FieldOfViewDamping`, `DesiredTargetViewportSize` (%), plus the read-only `RequestedFoV`.
  - It changes the FOV only, never the dolly distance. There is **no** "dolly to fit".
  - It is disabled during manager blends; FOV is interpolated in log space instead.

## 11. Adaptive cutscenes (Sequencer): PARTIAL; no dedicated runtime class
- What exists:
  - BE cameras are ordinary CineCameraActors. They can be bound in Level Sequences (possessable, spawnable or dynamic bindings) and keep following and composing live, so a shot adapts to wherever the character actually is.
  - LookAt, rig and Follow properties are `Interp` and can be keyframed.
  - `NotifyCameraCut` makes them snap.
  - Editor-only behaviour: Sequencer-aware piloting (`Private/Components/BlackEyeFollowComponentBase.cpp`/`BlackEyeLookAtComponent.cpp`), and `LinkedCamera` baking to a plain CineCameraActor.
- Gameplay↔cinematic blending:
  - There is no plugin code for it. It relies on the engine's camera-cut track blending (`CanBlend` / ease-in, present in `/Black_Eye/Demos/SEQ_GameDemo_Seamless`, `_Drive`, `_FollowChase`), which calls the PCM `SetViewTarget` with a blend time (engine behaviour, not verified here).
  - With `ABlackEyeCameraManager`, that blend becomes the composition-aware BE blend.
- Known issues from the changelog (2.0.7):
  - Converting a BE camera to Spawnable adds a Transform track that overrides Follow. Mute or delete it.
  - Spawnable subject properties need property tracks, or they reset in MRQ and in game.
- Demo sequences: `SEQ_GameDemo_{CrashZoom, Dialog, Drive, FollowChase, MultiShips, Seamless, Seamless_1, ShotList_Cloud, WalkOff}`.

## 12. Other requested items
- **Priority / layering:** integer priority stack only. There is no additive camera layers or rig stacking, and no per-property layering besides modifiers.
- **Per-axis damping:**
  - `FollowDamping` FVector is applied to **world X/Y/Z components** of the reference position (`FBlackEyeMath::SmoothDamp(FVector,FVector,FVector,dt)` on world vectors in `TickFollow`). The tooltip claims "in the orientation reference". **The code damps world axes.**
  - Look: separate yaw and pitch. Orbit: separate heading and pitch. FOV: separate damping.
- **Dynamic FOV:** see section 10. Also the orbit pitch→FOV curve and the collider deflection→FOV curve. **There is no speed-to-FOV feature.**
- **Look-ahead / prediction:**
  - LookAt `VelocityLookAheadTime` + `VelocityLookAheadDamping`, active only in Play. It shifts each look target by the damped (velocity × time); the velocity comes from the bone body, actor or component.
  - There is **no** follow-position look-ahead and no lead-in-movement-direction for the orbit.
- **Runtime tuning / Save in Play:**
  - Editor-only `UBlackEyePersistChangesSubsystem` (`BE/Source/Black_Eye_Editor/Private/BlackEyePersistChangesSubsystem.cpp`) copies property edits made on BE actors or components in PIE back to the matching editor actor, inside an undo transaction.
  - Enabled by CVar `BlackEye.EnableSiP`; the toolbar button by `BlackEye.EnableSiPExtensionUI`.
  - The **Black Eye Panel** (editor tab) has Create, Manage (setup wizard), Rig, Follow, LookAt, Debug and Utilities panels plus a live preview.
  - **Warning: the Manage panel's Setup Wizard creates and modifies GameMode, PlayerController, CameraManager BPs and a blend-list asset** (`SBlackEyeManagePanel.cpp` around lines 1012-1013). Do not run it outside the gated save path.
- **Debug CVars** (`Private/BlackEyeCVars.cpp`): `BlackEye.ShowSubjectBoxes`, `ShowCameraFrustums`, `ShowCameraGuides`, `ShowCameraNames`, `DisableDamping`, `SuspendCameraTick` (editor), `DisableDeprecationMessage`, `MaxBlackEyePanels`, `ShowPriorityStackInfo`, `ShowCameraManagerInfo`, `DrawCameraManagerBlendPath`. Log category `LogBlackEyeCameras`.
- **Camera shakes shipped:**
  - `/Black_Eye/Content/BP_CameraShake_Handheld` and `/Black_Eye/Content/BP_CameraShake_Handheld_Mild`: `CameraShakeBase` with `PerlinNoiseCameraShakePattern`. They need the GameplayCameras module for the pattern class.
  - **No other asset in the plugin references them.** No plugin code plays them, and the BE PCM does not apply PCM shakes (section 1).
- **Noise / handheld:** **NO** procedural noise in BE code. Only the two shake assets above.
- **Frame-rate-independent smoothing** (`Private/Utility/BlackEyeMath.cpp`):
  - Every `FBlackEyeMath::SmoothDamp` (scalar, per-axis vector, vector-length, quaternion slerp by angular distance) is `FMath::ExponentialSmoothingApprox(value, target, dt, SmoothTime)`. That is first-order exponential smoothing, frame-rate independent, with no velocity state and no overshoot. Damping value = smoothing time in seconds (0 snaps).
  - `SmoothDampAngle` wraps to the shortest path.
  - Orbit recentering uses `OrbitEaseInOutDamp`, a critically-damped spring with a velocity term (Unity-style SmoothDamp, `Private/Components/BlackEyeOrbitFollowComponent.cpp`).
  - Manager blends are time-based curves.
  - Exceptions to frame-rate independence: the orbit input path (no dt) and the deferred stack update (next tick).
- **Tick order:**
  - BE actors tick at `TG_PostPhysics`, high priority (`FBlackEyeUtilities::kCameraDefaultTickGroup = TG_PostPhysics`, `kCameraLateTickGroup = TG_PostUpdateWork` declared in `Utility/BlackEyeUtilities.h`/`.cpp`).
  - No tick prerequisite on the subject is added. An ActorComponent on the pawn that writes camera inputs in `TG_PostPhysics` has undefined order relative to the camera actor; use `TG_PrePhysics`/`TG_DuringPhysics` or add a prerequisite.
- **SpringArm:** BE has none and uses none. The orbit and collider replace SpringArm + `bUsePawnControlRotation`. A pawn camera on a SpringArm can still be a view target and a stack participant (through `CalcCamera` + `ICameraWithTagAndPriority`), and BE will blend to and from it.

## 13. Content inventory (`BE/Content`, 824 .uasset/.umap including 430 external actors)
- `Blueprints/`: `BP_DwellFollowPreview`, `BP_DwellFollowPreview_Views`, `BP_RigPreview`, `BP_HipHopDancing`, `MF_HipHopDancing_Blueprint` (editor and preview helpers).
- `Cameras/` (+`Gameplay/`, `Specialized/`): V1 deprecated BPs and redirectors only (Simple LookAt, Simple Driving, Cross Camera, Shot List; CineCam and Standard variants).
- `Content/`: the two handheld shakes, plus demo materials and textures (`M_BET_Mat`, `M_Glass_BET`, chrome and metal materials, `T_*`).
- `Data/`:
  - `DA_BlackEye_BlendList_Default`, `FieldOfViewOffsetFromDeflection` (CurveFloat), `LensPacks/*`
  - `BEC_CameraSwitcher_Actor` (V1), `BP_BEC_v2_CameraSwitcher_Actor` (Actor BP calling `SetViewTargetWithBlend`), `BEC_PrintActorCameraHelp` (ActorComponent BP)
- `Demos/`:
  - `L_GameDemo.umap` (World Partition, external actors). It places 47× `BlackEyeCineCameraActor`, 46× `BlackEyeTriggerVolume`, 20× `BlackEyeOrbitCineCameraActor`, 18× `BlackEyeCrossCineCameraActor` and 6× `BlackEyeShotListCineCameraActor`; counts are string-reference occurrences.
  - Some external actors reference `/Black_Eye/Demos/Orbit_GameDemo/L_Desert` and `L_GameDemo1`, which are not on disk (stale).
  - 9 `SEQ_GameDemo_*`.
  - `Shared/Blueprints`: `BP_BlackEye_Example_Character` (parent `ABlackEyeExampleCharacter`, which has no SpringArm or camera; movement uses control rotation; `bOrientRotationToMovement`), `BP_BlackEye_Example_GameMode_ThirdPerson`, `BP_BlackEye_Example_ThirdPerson_CharacterController` (sets `PlayerCameraManagerClass`), `BP_BlackEye_Example_ThirdPerson_CamManager` (parent `BlackEyeCameraManager`, blend list = the demo DA, tag `BlackEyeExamples.Default`).
  - `Shared/Data/DA_BlackEye_Gameplay_Example_Blend_List`, `Shared/Input/IMC_BlackEye_Example` + `IA_BlackEye_Example_{Look,Move,Jump}`, Mannequin and UAL demo animations.
- `Editor/`, `Models/`: editor UI and Slate textures, the camera proxy mesh `SM_BEC_Camera`, demo house and vehicle meshes.

## 14. Explicitly NOT present
- No `UCameraModifier`.
- No camera-shake playback and no procedural noise.
- No soft or hard-limit zones.
- No dolly-to-fit.
- No speed→FOV.
- No follow-position look-ahead.
- No custom blend curves (only the engine enum + exponent).
- No modifier blend times.
- No additive camera layers.
- No BP update-loop events.
- No standalone Follow/LookAt on non-BE actors.
- No dedicated gameplay↔cinematic manager class.
- No first-person mode.
- No legacy-input support for orbit (Enhanced Input only).
- No networking or replication of camera state (the PCM skips non-authority roles and dedicated servers).

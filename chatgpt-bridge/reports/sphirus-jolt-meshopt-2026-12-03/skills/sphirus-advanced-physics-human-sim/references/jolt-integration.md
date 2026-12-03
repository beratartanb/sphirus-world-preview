# Jolt Physics in Unreal 5.9 — how the SPHIRUS integration is built (verified 2026-12-03)

## Pinned sources (reproducible)

| Library | Version / commit | Licence | Where |
|---|---|---|---|
| Jolt Physics | 5.7.0, `cf16769bb0ede9c45d57d06068ff0689e9702f5c` | MIT (`LICENSE_JoltPhysics.txt` kept next to the sources) | `C:/Users/berat/SphirusBuild/ThirdParty/JoltPhysics-5.7.0` (shallow clone) |
| meshoptimizer / gltfpack | 1.3, `9e1f07b159d3cb777f1c67ed31fc11fd117986f4` | MIT | `C:/Users/berat/SphirusBuild/ThirdParty/meshoptimizer-1.3` |

Rebuild both stand-alone (CMake, VS 18, Release) with `ThirdParty/build_tp.sh`. That script also builds Jolt's UnitTests, PerformanceTest and HelloWorld, and meshoptimizer's DLL, gltfpack and demo. Logs: `ThirdParty/build/*.log`.

Stand-alone verification (2026-12-03):
- Jolt UnitTests: 646/649 passed (`jolt_unittests.log`). The 3 failures do not touch the CPU rigid-body/ragdoll path used here:
  - `TestComputeDX12` and `TestHairGPU`: GPU compute shaders. The Shaders were not compiled for this build, and compute is not used.
  - `TestEstimateCollisionResponse`: a float-tolerance miss, 1.066e-6 vs 1e-6.
  Re-check if compute or EstimateCollisionResponse is ever used.
- Jolt PerformanceTest ragdoll and CharacterVirtual scenes ran (`jolt_perf_ragdoll.log`, `jolt_perf_cv.log`). PerformanceTest looks for `Assets/` in parent folders, so the exe is copied to `JoltPhysics-5.7.0/Build/bin`.
- meshoptimizer tests passed (`meshopt_tests.log`).

## Plugin layout (`SphirusJolt`, sandbox `C:/Users/berat/SphirusBuild/JoltLab/Plugins/SphirusJolt`)

| Module | What it is | Build rules that matter |
|---|---|---|
| `SphJoltCore` | Jolt sources compiled as a UE module | `PCHUsage = NoPCHs`, `bUseUnity = false`, no exceptions, `OptimizeCode = Always`, third-party warnings off. Defines `JPH_OBJECT_LAYER_BITS=16`. Modular link: `JPH_SHARED_LIBRARY` is PUBLIC and `JPH_BUILD_SHARED_LIBRARY` is PRIVATE. Keep `Jolt/Shaders/*.h`: `Hair` includes them even with compute disabled. Needs a `SphJoltCoreModule.cpp` with `IMPLEMENT_MODULE`. |
| `SphirusJolt` | Unreal-facing code | Includes Jolt headers ONLY in `.cpp` files, between `THIRD_PARTY_INCLUDES_START/END`. Public headers expose plain UE types (pimpl). |

- `.uplugin`: `EnabledByDefault: false`, Win64 only.
- Runtime kill switch: CVar `sph.Jolt.Enable 0`. The subsystem is then not created, and a Jolt backend request falls back to Chaos.
- Threads: `sph.Jolt.Threads` (default 4).

Build command (sandbox): `Engine/Build/BatchFiles/Build.bat JoltLabEditor Win64 Development -Project=<uproject> -WaitMutex -NoHotReloadFromIDE`.
- `-NoHotReloadFromIDE` is REQUIRED while any other editor (the game project's) has Live Coding active. Without it UBT refuses: "Unable to build while Live Coding is active".

## Ownership and frames

- **One owner per body.** Chaos remains the authority for the world, the capsule and all game bodies.
  - The Jolt world holds only mirrors: static boxes (`MirrorStaticBox`) and kinematic movers (`MirrorKinematicBox`, moved every frame from the Unreal transform).
  - It also holds the human's ragdoll bodies, which exist only in Jolt.
  - Jolt never writes an Unreal body. Chaos never sees the Jolt ragdoll.
  - The visible mesh is a `UPoseableMeshComponent` written from Jolt body transforms.
- **Units:** cm ↔ m (×0.01 / ×100). Same axes (Z up, right-handed in both after the swap below). Gravity (0, 0, -9.81).
  - `FQuat` ↔ `JPH::Quat` map component to component.
  - Jolt capsules are along Y. Unreal capsules (sphyls) are along Z, so rotate the shape +90° about X.
- **Ragdoll body frame = bone frame.**
  - `DriveToPoseUsingMotors` takes LOCAL child-to-parent rotations (`SetTargetOrientationBS`), not world rotations.
  - `CreateRagdoll` overwrites body user data; set your own user data per body AFTERWARDS.
- **Constraint mapping from a Physics Asset (`FConstraintInstance`):**
  - Swing1 (about Z) → `mNormalHalfConeAngle`.
  - Swing2 (about Y) → `mPlaneHalfConeAngle`.
  - Twist about X.
  - Frames in world space: `GetRefFrame(Frame1/2) × bone transform`.
  - The constraint's parent overrides the bone-walk parent. Jolt's skeleton needs parent index < child index.
- **Self collision:** the PA's `CollisionDisableTable` + parent-child (`DisableParentChildCollisions`) + grandparent pairs, applied with a `GroupFilterTable`. A group per character means different characters still collide.
- **Tick order:**
  - The `USphJoltSubsystem` step runs in `TG_DuringPhysics`.
  - The component drives in `TG_PrePhysics`, after CMC (tick prerequisite), and reads in `TG_PostPhysics` through its own `FTickFunction`.
  - That tick function needs `bCanEverTick = true` before `SetupActorComponentTickFunction`, or it is silently never registered and every metric reads 0.
  - Step: `dt` capped at 1/15 s; collision steps = `ceil(dt·60)`.
- **Memory:** Jolt allocations go through `FMemory` (`JPH::Allocate = FMemory::Malloc` …). `Factory` / `RegisterTypes` are ref-counted across worlds.

## Drive model (what "living" means here)

**Soft keyframe** (Jolt's SoftKeyframedRig idea), per body each frame:
`v = v0 + (v_target − v0)·S − g·dt·S`
- `v_target` reaches the animated transform in one step.
- `S` is the region strength in 0..1.
- The gravity term cancels gravity in proportion to the strength.
- Jolt's sample adds `+g·dt`. A/B in the lab (`sph.Jolt.GravityCancel`, runs 6 vs 7) showed no measurable tracking difference at these strengths. Keep the physically correct sign.

Optional joint motors: `DriveToPoseUsingMotors`, frequency 6 Hz, damping 1, torque 40 N·m/kg. In ragdoll state a 0.25 "muscle tone" keeps the body from being a loose doll.

Region strengths:

| Region | Strength |
|---|---|
| Core | 0.95 |
| Head | 0.90 |
| Arms | 0.85 |
| Legs | 0.97 |

A hit lowers its region (and part of the core). Strength recovers with tau 0.35 s.

Push decision: dv = J/M; capture-point offset x = dv/√(g/0.95 m).
- x < 8 cm: local reaction only.
- x < 55 cm: catch step. The capsule gets the momentum through `CharacterMovement->AddImpulse(dv, true)`. Never `LaunchCharacter`, which enters Falling and gives a false landing dip (shared lesson V552).
- Otherwise: fall.
- Also a fall: disturbance (simulated vs animated CoM) above 30 cm for 0.15 s.

Ragdoll and get-up:
- During ragdoll, CMC is disabled and the capsule follows the pelvis at ground + half height.
- After 1.2 s and 0.5 s of rest, the get-up starts.
- The clip is chosen from the pelvis front (face up / face down). It is aligned in yaw (pelvis→head) and position (pelvis), and strength ramps up from 0 over 0.6 s. The visible pose is always the simulated pose, so there is no pose pop.

## Traps found (each cost a run)

1. **Simulated Chaos skeletal mesh attached to the capsule.** Every capsule teleport (ragdoll follow, get-up alignment) re-teleports the simulated bodies, so the body runs away and leaves the world. Detach the simulated mesh (`DetachFromComponent(KeepWorldTransform)`).
2. **Ground trace miss returned `Z − 1000`.** The ragdoll capsule follow then chased it down 9 m per frame. A miss must return the probe point.
3. **`ComputeTargets` called before `BuildBodies`.** There were no bodies yet, so the targets stayed identity and every actor spawned later had its ragdoll born at the world origin; the drive then flung it across the map (impacts, ragdoll). The hero hid this because each scenario rebuilt it with `ResetBody`.
4. **`FParse::Value` stops at a comma by default.** `-X=8,24` reads `8`. Pass `bShouldStopOnSeparator = false`.
5. **A sandbox project loads the engine's `ModelContextProtocol` plugin.** It tries to bind 127.0.0.1:8000, the game editor's MCP port. The run of 2026-12-03 (showcase) still logged the bind attempt with the plugin disabled in the `.uproject`. It failed harmlessly because the game editor holds the port. If a sandbox ever starts first, pass `-ModelContextProtocolPort=8010`.
6. **`SetPhysicsAssetOverride` does not exist on `USkeletalMeshComponent`.** Use `SetPhysicsAsset(PA, true)`.
7. **Deleting `Jolt/Shaders` breaks the build** (`HairStructs.h`).

## Lab results (sandbox `JoltLab`, fixed step 60 FPS, 1280×720, 2026-12-03)

Data: `JoltLab/Saved/SphLab/`
- `20261203_180409`: run13, the final full run;
- `20261203_180630`: run14, Chaos without the grandparent filter;
- `20261203_175515` / `_175809`: runs 6 and 7, the gravity-cancel A/B.

The character is the UEFN mannequin and its physics asset: 21 bodies.

| Scenario | AnimOnly | Jolt | Chaos |
|---|---|---|---|
| Walk track avg / max (cm) | — | 3.3 / 10 | 2.8 / 8.8 |
| Run track avg (cm) | — | 6.8 | 6.7 |
| push_catch pose jump max (cm) | 5.6 | 3.5 (13.4 with LaunchCharacter) | 5.8 (15.0 with LaunchCharacter) |
| push_fall: ragdoll / get-up / locomotion again (s) | — | 1.23 / 2.55 / 7.50 | 1.23 / 2.63 / 7.58 |
| Controller ms (1 character) | 0.11 | 0.14 | 0.15 |

Crowd, frame ms (x1 / x8 / x24):

| Backend | x1 | x8 | x24 |
|---|---|---|---|
| AnimOnly | 2.62 | 2.70 | 4.48 |
| Jolt | 2.62 | 3.03 | 5.13 |
| Chaos | 2.83 | 4.18 | 8.16 |
| Chaos without the grandparent filter | 2.80 | 4.12 | 7.65 |

- Jolt step: 0.144 / 0.255 / 0.487 ms (4 threads).
- Every crowd character stayed in locomotion (`not_in_locomotion` 0).

Stand-alone Jolt PerformanceTest:
- CharacterVirtual: 573 steps/s on 1 thread.
- Ragdoll scene: 70 steps/s on 1 thread, 352 on 8.

Reading the results:
- **Tracking and recovery timings are equal** across Jolt and Chaos within noise. The fall shapes differ: Jolt tends to a forward crumple, Chaos to a sideways spread. Both get-ups looked continuous at 4 shots/s. A full-speed video was NOT reviewed.
- **`AddImpulse` instead of `LaunchCharacter`** for the catch step cut the pose jump 3–4× on both backends. This is the transferable win.
- **The grandparent filter has no measured cost effect** (run14). The earlier 366 ms Chaos crowd was trap 3 (origin spawn), not self-collision.
- **The gravity-cancel sign** made no measurable difference.
- **The stairs `min foot clearance`** (−15.8 / −20.8 cm) is affected by a trace artefact: the probe hits the step top. Do not use it as a verdict.
- **The `push_fall` pose jump of 99–127 cm** is a capsule-relative metric artefact at the get-up alignment teleport, not a visible pop.

**Not built in the lab (NOT_TESTED):**
- hand protection during the fall;
- wall reach and touch;
- climbing;
- CharacterVirtual inside UE;
- Black Eye camera coupling;
- input-latency measurement with a real player.

**Decision (2026-12-03).** Jolt is NOT promoted into `sphirus_UE59`. It is not measurably better on the single-character game path; it only wins in cheap crowds, which the game does not have. It stays a sandbox research tool, with switch `sph.Jolt.Enable` and the disabled-by-default plugin. The methods above transfer to the existing production owners.

## When to use Jolt directly vs its methods on Chaos

- **Jolt directly:**
  - an isolated simulation (offline motion synthesis, ragdoll pose search, research, many cheap characters) where nothing in Unreal needs to touch those bodies;
  - a crowd of powered ragdolls, where its physics overhead (frame minus anim-only) is 4.5–5.7× lower than a Chaos skeletal mesh (see the lab results).
- **Methods on Chaos (preferred for the game):**
  - the soft-keyframe velocity drive with gravity cancel;
  - region strength with recovery;
  - the capture-point push rule;
  - grandparent collision filtering (contact quality only, no measured cost effect);
  - the detached simulated mesh;
  - get-up selection from the lying pose.

  None needs a second physics engine. The production pawn's physical owners (BP_HybridA_Player FL/IMP, the Rehab reaction/recovery branch) stay the single owner: extend them, do not add Jolt to the pawn.

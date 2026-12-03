# SPHIRUS — physical hit direction and grounded movement, V559

2026-12-03. **all six phases are OPEN.** This is an implementation checkpoint, not completion or production promotion. The verified production changes through V432, the saved traversal/control work, PBIK alternatives, camera alternative and EnviroSense work remain preserved.

Two physical-reaction faults were reproduced and corrected in the existing isolated `BP_RehabRecovery` candidate. No new movement controller was added. Both switches remain OFF by default, pending broader contact/visual regression and cold reload.

## 1. A light collision could drive the arm toward the incoming object

Current `BP_HybridA_Player.ReceiveHit` computes `RC_NS` using the other component's velocity **after** Chaos has resolved the collision. A rebounding object can reverse that sign. A separate high-impulse branch corrects it only above `RC_Mass * 200`, so a heavy object can hide the defect.

Real 30 cm cubes struck a stationary saved child at 600 cm/s; tests did not write FL/IMP reaction state. The physics engine supplied the actual collision events. The player then received an ordinary D input through the existing input path.

| Case | Actual normal impulse, kg·cm/s | Pawn contact normal Y | Commanded arm velocity change Y, cm/s | Result |
|---|---:|---:|---:|---|
| V549, 1 kg, old direction | 793.07 | −1 | +194.36 | Opposite the incoming force |
| V550, 1 kg, corrected direction | 787.19 | −1 | −188.53 | Follows the contact normal |
| V551, 30 kg, corrected direction | 23,544.45 | −1 | −392.41 | Existing strong-hit direction retained |

`RehabImpactNormalDirection` replaces the old sign calculation only for an actual nonzero physics impulse from a simulating component. Its `RehabPhysicalReceiveHit` branch uses the receiving actor's contact normal. The ordinary parent route and existing recovery/reimpact branches remain available. Magnitude/threshold policy is deliberately unchanged in this comparison; it remains a separate issue.

Engine evidence: UE5.9 `Actor.cpp`, `AActor::DispatchPhysicsCollisionHit`, lines 5735–5779 forwards receiver contact normal to `ReceiveHit` before delegates. `SceneComponent.h:690` declares the inherited `IsSimulatingPhysics` API. V549 records the pawn's own normal and resulting command, not an inference from the projectile's normal.

The opposite-side V547 counter struck the driver mesh rather than the capsule and never crossed the current response threshold. It is **not** a matched left/right symmetry PASS. Post-collision speed, collision owner and severity classification still need separation.

## 2. A horizontal shove unnecessarily made the grounded character fall

The current IMP consumer calls `LaunchCharacter` for horizontal push. That enters CMC Falling even with zero upward velocity, producing a short artificial descent and a landing-like body dip.

`RehabGroundedImpactPush` replaces that call, only for an owned physical hit while grounded, with `CharacterMovementComponent.AddImpulse` using the **same horizontal velocity-change budget**. CMC remains the sole movement owner. No movement-mode setter, teleport, montage or input lock was added. The pending ownership marker is consumed once and cleared on full-fall escalation.

| Matched diagnostic-view comparison | V555: LaunchCharacter | V556: grounded CMC impulse |
|---|---:|---:|
| Actual collision impulse, kg·cm/s | 23,636.05 | 23,640.02 |
| Falling samples | 2 | 0 |
| Lowest vertical velocity, cm/s | −61.61 | 0 |
| Capsule height excursion near impact | 1.55 cm | Numerically zero |
| D input → positive acceleration | 2 samples / 51.86 ms | 2 samples / 48.57 ms |
| Input-ignore / montage samples | 0 / 0 | 0 / 0 |
| Final velocity | Zero | Zero |

V553 independently repeats zero false Falling and one owned push. V554's light collision produces zero whole-character pushes. Every new run ends with its pending push cleared. Reversing actual velocity takes longer than accepting input because the character must brake; those are reported separately.

Engine evidence: `CharacterMovementComponent.cpp:6880` accumulates the impulse; `ApplyAccumulatedForces` at line 11918 changes grounded mode only when a sufficient vertical impulse/force overcomes gravity. The selected `bVelocityChange=true` preserves the previous gameplay velocity budget. This is **not yet a mass-calibrated human balance model**.

## 3. Visual evidence and limits

Four actual viewport videos are retained locally: V549/V550 use the game camera; V555/V556 use the same temporary front-oblique full-body diagnostic camera. Encoded averages are 32.68, 33.42, 33.23 and 33.86 FPS respectively, with zero encoder-dropped frames. These are measured presentation rates, not fixed timestep tests or a steady-60-FPS claim. Mean telemetry rates are approximately 38–44 samples/s. Capture includes setup/cleanup; only the test-pawn interval is evidence.

Reviewed 24 consecutive native frames around impact from **each** video, 96 frames total. The grounded candidate visibly reduces the exaggerated landing-like knee/body dip. The corrected light-hit arm response is small; the numerical sign fix alone is not a visual-quality PASS. Full-speed playback and complete transition coverage remain NOT_REVIEWED. V555 also shows memory-pressure/shader-related stalls; no streaming budget or quality setting was raised to conceal them.

Remaining failures/limits:

- Several right-side hits resolve on the capsule while the nearest driver body is roughly 7–11 cm away. A capsule collision is not evidence of visible skin contact. No visible surface acceptance is claimed.
- No convincing support-dependent catch step, protective hand action or natural stumble has been established by this work. Lateral displacement still needs foot/support scrutiny.
- Legacy severity uses post-collision velocity and a 60 kg proxy. Read-only live inspection found driver mass 67.05 kg, forearm 1.2 kg and upper arm 1.8 kg. The visible mesh returned zero because its bodies were not instantiated for physics; that does not establish a zero-mass asset.
- These are partial physical responses, not new full ragdoll/get-up acceptance. W-held physical-fall reproduction remains OPEN; the earlier floor-triggered CT drift fix is preserved.
- The game camera crops the lower body in these particular impact tests. The diagnostic view does not count as an action-camera PASS.

## 4. Test integrity and saved changes

Ten real-collision runs produced 4,124 samples, with no recorded runtime-log error, cleanup error or input-ignore state. D input reached positive acceleration in two sampled frames; this is console-input-path timing, not hardware latency. All final speeds were zero.

V543 found another important test-integrity defect: old `BP_RehabReaction.GR_Contact` still contained the pre-V432 fixed −70 cm trip ray inside its enabled override. V544 updates that isolated override to the already verified capsule-bottom-relative ray, preserving its default-OFF state. It was compiled/saved/read back; this old candidate's own runtime retest remains PENDING. Never assume a copied test override inherits later parent corrections.

Only these content packages changed in this checkpoint:

1. `/Game/Sphirus/Test/CodexRehab_20261201/Physics/BP_RehabReaction` — stale test ray repair.
2. `/Game/Sphirus/Test/CodexRehab_20261201/Physics/BP_RehabRecovery` — isolated direction and grounded-push alternatives.

Verified manifests: `reaction_ray_v544`, `impact_normal_v548`, `grounded_impact_v552`. The first direction installer hit a DSL inherited-function-owner error before saving. It was corrected to the actual `SceneComponent` declaration, rebuilt, read back and saved under the same manifest. The safety check later needed a Windows long-path prefix to read its existing backup; the backup itself was present and verified.

V558 confirms editor PID 189588, UE5.9.0-60738873, no PIE, no active test callback, no dirty content and all new switches OFF. The background-throttle override was memory-only and restored; existing settings-file hashes were checked. Protected production, project and world package hashes are unchanged. House construction dirt remains in memory, unsaved and undiscarded. Editor autosave wrote separate `Saved/Autosaves` copies, not the production map. Cold reload of these new candidates remains PENDING.

Local evidence root: `Saved/CodexRehab_20261201/` in the active UE59 project:

- `BP_HybridA_Player-reaction-owners-v543.dsl`, `reaction-ray-v544.dsl`.
- `impact-normal-v548.dsl/.json`, `grounded-impact-v552.dsl/.json`.
- `physical-impulse-v545…v556-*.json`, `physical-impulse-summary-v557.json`.
- `video-v549.mp4`, `video-v550.mp4`, `video-v555.mp4`, `video-v556.mp4`, corresponding recording metadata and `vNNN-impact-native-01/02.png`.
- `physical-state-v558.json`, `checkpoint-hashes-v559.json`.

No third-party source assets or raw vendor graphs are published with this original report. No Bridge latest update is made.

## 5. Continuing priorities

All six phase lists remain open. These two narrow faults must not expand into another indefinite gain-tuning loop.

| Phase | Next concrete gate |
|---|---|
| Anatomy / architecture | Preserve PBIK gains; compare driver and visible-body contact ownership only where there is a demonstrated visual failure. |
| Player control | Preserve standing ledge, support-confirmed release and V432 drift fixes; finish the standing jump → grip → mantle → immediate move chain with valid visible contacts. |
| Physical reactions | Separate capsule/body contact from actual surface contact and derive severity from the event; evaluate a support-dependent catch step without forcing an authored fall. Cold-reload the two saved fixes before promotion. |
| Traversal | Finish reliable rung/ledge contacts and ladder top exit, keeping interruption and direction-change contracts. |
| Camera | Keep the V542 temporal path alternative; solve actual contact visibility and close-space framing, not another FOV-only pass. |
| Hands / expansion | Keep the real HISM surface query and same-frame owner; resolve the remaining left-hand/arm penetration before broad rollout. |

Technical evidence for the two narrow faults is positive. General visual acceptance and user acceptance remain pending; no motion family is declared finished.

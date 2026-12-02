# Sphirus rehabilitation — idle ownership correction, V127–V133

IN_PROGRESS. All six rehabilitation phases remain open. This is a narrow production correction, not acceptance of the character, retarget architecture, jump, crouch, traversal or camera.

Active project: `C:/Users/berat/Documents/Unreal Projects/sphirus_UE59`, UE5.9 CL60738873. The user confirmed that their earlier editor close was for a CoPilot update; it is not evidence of an editor crash.

## Independently identified owner

The production `AC_Sph_Motion` EventGraph schedules full-body idle-break montages in DefaultSlot. Entry already required low XY speed/input and grounded movement. Continuation only checked XY movement input or whether its IdleClip was still playing. It did not release its montage on loss of ground or crouching, and entry did not exclude crouching.

Thus CMC could jump or shrink the capsule while the visible body still played a standing idle. Motion Matching selected the correct jump/crouch clip but its actual output branch was inactive. This is an authored gameplay ownership error, not evidence that the purchased source jump/crouch animation is defective. It is also not an ignore-movement-input lock: all recorded cases below have zero ignored-input frames.

Exact owner anchors: `K2Node_CallFunction_426` IsPlayingSlotAnimation(IdleClip); `K2Node_CallFunction_430` StopSlotAnimation; `K2Node_IfThenElse_3/4` cancellation and ownership branch; `K2Node_CallFunction_434/435` movement component/IsMovingOnGround; `K2Node_CallFunction_441` eligible idle-time accumulation. These paths were read from the live graph, not inferred from historical reports.

## Counter tests

Every row is an eight-second, actual-input PIE recording in the isolated traversal lab. Natural scheduling starts the owned idle before the injected key. No synthetic idle montage or modified idle timer was used. Timing is post-tick sampled; one-frame precision is not sub-frame latency proof.

| Run | Chain / action | Actual FPS | Idle montage still owns incompatible frames | MM resumes after physical state changes |
|---|---|---:|---:|---:|
| V127 | PBIK candidate, original idle cancellation, standing jump | 29.990 | 15/15 falling frames | 40 frames / 1.333 s; only after W |
| V128 | Same candidate, ground-exit correction | 30.006 | 0/15 | 1 frame / 33.33 ms |
| V129 | Ground-only correction, crouch | 29.994 | 52/52 stationary crouch frames | 55 frames / 1.833 s; only after W |
| V130 | Standing-grounded eligibility correction, crouch | 29.940 | 0/52 | 1 frame / 33.33 ms |
| V131b | Production retarget/contact/procedural chain, jump | 30.007 | 0/15 | 1 frame / 33.33 ms |
| V132 | Production retarget/contact/procedural chain, crouch | 29.991 | 0/52 | 1 frame / 33.33 ms |

In corrected cases, IdleOn and the active montage clear in the first measured falling/crouched frame. Injected key to CMC falling/capsule crouch remains two sampled frames, about 66.67 ms at 30 FPS. This fixes a pose override; it does not establish the control-return budget for ledge traversal. Active montage disappearance does not prove zero residual montage blend weight.

V128–V130 use the isolated PBIK candidate, coherent lower-body blend profile and disabled driver procedural counters. V131b/V132 deliberately restore the production chain: no PBIK mesh/AnimBP swap, no coherent-profile override and no disabled procedural/driver-IK counters. Only the tested idle policy is enabled on the PIE component. Natural idle selection and phase can differ between runs; this is a controlled ownership-condition comparison, not a frame-identical clip-quality comparison.

## Implemented correction and preservation

The existing component now shares a standing-grounded eligibility condition between idle entry and continuation. Loss of eligibility cancels only through the existing IsPlayingSlotAnimation(IdleClip) guard. Ground/stance exit uses a 0.05 s blend-out; ordinary XY-input cancellation retains 0.3 s. Existing idle choices, schedule defaults and execution links are unchanged. No actor movement, input-lock, camera, mesh or source-animation writer was added.

V128 adds five pure data nodes; V130 adds four more. EventGraph count is 1328→1337. The historical counter name `RehabIdleGroundExit` is retained for run compatibility; after V130 it covers standing-grounded entry and continuation. V133 sets its production default true. Retarget, PBIK and blend-profile candidates remain unpromoted.

The V133 write saved AC_Sph_Motion, then the runner reported GUARD_DIRTY for dependent `/Game/Sphirus/Player/GASP/BP_Sph_GASPCharacter`. A proposed reload and a proposed save were both rejected by automatic approval review because potentially mixed user/compile state could not be ruled out. Neither rejected action executed. The user explicitly approved backing up the disk version and saving only that Blueprint. A new exact-package manifest verified the disk backup; the gated package-only save preserved all in-memory content. No reload, discard or additional compile was used. ExitEditor then succeeded with discard disabled. Do not label every dependent change as proven exclusively agent-generated.

Rollback manifests under `Saved/Codex/SHME_V233_20261027/checkpoint/manifests/`: `rehab_idle_ground_exit_v128`, `rehab_idle_stance_v130`, `rehab_idle_policy_v133`, `rehab_idle_dependent_preserve_v133`. The last preserves the dependent's prior disk version (SHA256 `5f9bb0b2a1dbadac461cdba24b422b00d4652d101b292a9529eb3cc5c9740b0c`). Component build records and dependent preservation record are in `Saved/CodexRehab_20261201`.

Clean-reopen saved-default regression V133: **verified**. The production component inherited true without a runtime policy override. 369 samples, 46.100 actual FPS despite a 60 FPS cap; real 60/120 FPS coverage remains NOT_TESTED. Idle montage owned 0/23 falling frames; MM resumed one measured frame later (37.79 ms in that interval). 137 crouched frames had no idle ownership; the sequence ended standing with no input lock, runtime-log or cleanup error. The visible body used the production `ABP_Sph_Body_GASP`. Post-test content/map dirty lists were empty. See `idle-eligibility-saved-verification-v133.json`. This verifies saved policy behavior, not full movement quality.

## Visual evidence and limits

Native-rate MP4s V127–V132 are retained locally with zero reported encoding drops. Consecutive side-view frames inspected include V127's idle body in flight, V128's returning jump pose, V129's standing body despite crouched capsule, V130's restored crouch transition and V131b's production jump. These are actual rendered frames, not source-animation preview or sparse 0.3-second snapshots. They do not constitute full-speed playback review, front-view self-contact review or player-camera acceptance.

The jump now visibly articulates, but fast pose entry, near-straight production knees and landing/stance quality remain unresolved. The diagnostic camera still has a capsule-height-related crouch snap. Small, dark far-side limbs limit finger/self-contact conclusions. No visual PASS or user acceptance is assigned.

Local primary evidence: `player-pose-candidate-v127-owned-idle-jump.json`, `player-pose-candidate-v128-idle-ground-exit.json`, `player-pose-candidate-v129-owned-idle-crouch.json`, `player-pose-candidate-v130-owned-idle-crouch.json`, `player-pose-production-v131b-jump-owned-idle.json`, `player-pose-production-v132-crouch-owned-idle.json`, corresponding `owned-idle-jump-*` / `owned-idle-crouch-*` analyses, `video-v127/128/129/130/131b/132.mp4` and metadata. Videos and purchased raw content are not published.

## Measurement failures retained

- V124 selected a jump clip while a competing natural idle montage suppressed its branch. V125 had no such idle override. Their 80→200 PBIK iteration results are therefore not a strict paired proof of numerical improvement. The improved residual measurements are descriptive until pose/owner conditions are matched.
- Probe warmup that waits for an active MM output can censor the exact idle-override failure. The new case explicitly waits for owned idle and does not require that probe warmup.
- V131 read the MM stack but a recorder indentation error only serialized it when a shadow mesh existed. The production case had shadow=false. The analysis correctly refused missing data; V131 is retained as incomplete MM evidence. Serialization is now independent of the shadow, and V131b repeats the case successfully.
- A clean build/save/start/end or selected clip name is not evidence of the evaluated visible pose. Record branch relevance, montage owner and physical state together.

## Remaining engineering work

The isolated PBIK solver uses actual FK geometry and real surface constraints, avoiding the rejected common virtual-plane reach workaround. V123–V125 showed useful flat-floor results but free-limb residuals, temporal plants, slopes/stairs, self-contact, actual render-performance coverage and full-speed visual acceptance remain open. A dual-skeleton architecture has not been universally accepted; direct MetaHuman retargeting has not been proven superior.

Next after saved-default verification: retain this narrow idle fix, return to free/support limb ownership and real surface continuity in the isolated architecture comparison. Do not spread it to all 72 moves. Standing high-edge catch, ladder control, physical stumble/fall/get-up, infinite-slide reproduction, production action camera and EnviroSense remain OPEN. No new asset purchase is needed for the work currently identified.

Follow-up separation of free-leg samples confirms unwanted coupling: V125 left knee differs by 1.586 degrees with support=0 and effector weight=0 while the other leg has weight=1. Right unconstrained free knee differs by 1.225 degrees. These maxima are not collision-constrained free-foot corrections. A separate free left-foot sample genuinely requests +0.820 cm floor clearance with weight=1; preserving that collision response is required. Do not erase all free-foot corrections indiscriminately.

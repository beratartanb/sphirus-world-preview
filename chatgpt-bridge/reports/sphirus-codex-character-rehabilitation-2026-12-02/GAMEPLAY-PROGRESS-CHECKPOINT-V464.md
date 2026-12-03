# SPHIRUS V464 — Traversal exits, consecutive actions and the game camera

2026-12-03. **The rehabilitation is incomplete; all six phases are OPEN.** The verified V432 production floor-trip fix and earlier anatomy/retarget gains are preserved. This block changes only the existing isolated traversal component and test pawn. The mantle remains default-disabled because visible support is not accepted.

## Concrete changes and evidence

`AC_RehabLedge.RehabMantleTick` now relinquishes its action when controller or movement ownership is lost. `BP_RehabLedge.ReceiveTick` avoids the controller-dependent parent path while unpossessed. Its new `ReceiveControllerChanged` handles immediate action cleanup and temporarily suspends the existing controller-dependent `SphCamera` and `SphMotion` components. Repossession restores each component's recorded prior Tick state; it does not blindly enable them. No additional camera or movement controller was created.

The existing `RehabFinishMantle` stops only its montage, removes its named warp target and clears its action/contact state. It preserves an external movement mode and the V441 foreign-montage ownership correction. No fixture is ignored by capsule collision and no mantle teleport is added.

| Case | Observed result |
|---|---|
| V447 support destroyed | Own action exits to Falling one sample after destruction; lands, no lock or warp target remains |
| V448 support moved 30 cm sideways | Same one-sample safe rejection; moving-platform traversal is still unsupported |
| V449 new ceiling during mantle | **Failure retained:** capsule changed to Falling/Walking but mantle continued until its montage ended, 69 samples after obstacle insertion |
| V455 same ceiling after V452 | Exits on the first observed changed movement mode, two samples after obstacle insertion; own montage/warp cleared, ends Walking |
| V459 controller transferred away and back | Immediate event cleanup; no controller-dependent component errors; previous enabled states restored |
| V458 camera already disabled before transfer | Motion resumes, camera remains disabled; verifies prior-state preservation |
| V454 duplicate Space during mantle, then new jump | One mantle start; duplicates do not restart it; post-release jump succeeds |
| V461 same chain after clean editor reopen | One mantle, supported release, new jump two samples/66.67 ms after injected Space; final Walking/unlocked |

V447–V459 completed valid cases run at approximately actual 30 FPS. V461 is the first cold run after reopening: 256 samples, actual 29.59 FPS and a delayed first sample. It is recorded as cold evidence, not silently replaced by a warm run.

The new ceiling case also activates the existing RC/IMP reaction path: V455 records RC_N increasing, IMP_Fire/IMP_Act and IMP_Push=0.35 around the mode change. The production parent contains the corresponding IMP LaunchCharacter path. The corrected traversal exit does not compete to reacquire Flying after that handoff. This does not establish a complete physical balance or protective-hand system.

## Failure history is retained

V450 directly removed the only player controller and triggered existing null-player/controller assumptions in the pawn and laboratory actors. The bounded log guard stopped the test. It is invalid, not a lifecycle PASS.

V453 transferred possession to the existing quarantined lab pawn so global player queries remained valid. The traversal exited, but the test pawn's original camera and motion components still dereferenced its missing controller. V456 added the targeted component lifecycle policy described above.

V457 then reached repossession but the surrogate original pawn had become tick-enabled during possession and errored after losing its controller. The test harness now reasserts that surrogate's existing quarantine immediately after possession. It does not disable or conceal errors on the character being tested. V459/V458 complete with no recorder, cleanup or matching runtime-log error. The old failed recordings and their log ranges remain available. General no-player laboratory behavior is still an open issue.

Fault injection runs change only disposable PIE actors or possession. Ordinary mantle execution remains in the saved Blueprint; Python does not own its motion, warp or exit.

## The saved mantle and existing action camera work together

V462 uses `BP_RehabCameraPawn` and the existing default-disabled camera improvements, with a rear wall, live controller-look injections, repeated Space and the post-mantle jump. V463 runs the same scenario with coupled aiming disabled. This is an integration check of the existing camera architecture, not a new parameter search or camera-manager replacement.

| Measurement | V462 coupled aiming | V463 disabled |
|---|---:|---:|
| Actual FPS | 29.74 | 29.99 |
| All six body landmarks inside frame while hanging | 64/64 | 43/64 |
| Finger landmarks inside frame while hanging | 64/64 | 48/64 |
| Edge inside frame while hanging | 64/64 | 51/64 |
| Body and edge inside frame during mantle | 78/78 | 78/78 |
| Body inside frame during first second after release | 30/30 | 30/30 |
| Camera overlap, point/native probe | 0/0 | 0/0 |
| Right-hand world occlusion during mantle | **21/78** | **21/78** |
| Injected look changes reflected next sample | 18/18 | 18/18 |

Both retain `BP_Sph_CameraManager`, the pawn view target, one camera authority and zero actor yaw before release. V462 includes cold camera setup and has 257 total samples versus 270 for V463; it is not a frame-identical render benchmark. The corresponding hang/mantle sample groups above have equal counts.

The initial look analysis incorrectly compared raw AddYawInput to output degrees and reported zero exact matches. The installed UE5.9 `APlayerController::AddYawInput` at PlayerController.cpp:6097–6099 applies legacy scaling. A read-only live measurement of `BP_PC_GR_GraceRanger` confirms legacy scaling enabled, yaw 2.5 and pitch -2.5. With that unchanged existing scale, all 18 look events in each run appear the next sample. The original invalid comparison is retained; `look-input-review-v464.json` is the correction. Raw yaw near 360 is angular wrapping, not a camera spin; normalized maxima are 18.60/18.69 degrees. Hardware input latency is not tested.

## Visual judgment and promotion boundary

`video-v462.mp4` contains 665 rendered frames, no encoder drops, 22.957 seconds and achieved recording rate 28.968 FPS. The measured simulation rate is separate. Consecutive windows around t=3.2 and t=5.4 were extracted; the first sheet of each was inspected.

The body, climb and subsequent jump are readable in those game-camera windows. The camera improvement does **not** fix the visibly unsupported palms, inadequate load transfer or the right-hand occlusion. Full mantle: **VISUAL FAIL/OPEN**. Camera integration: **PARTIAL/REVIEW_REQUIRED**. Full-speed playback, evaluated contact skin/cloth, real house/forest geometry and user acceptance remain unverified. Diagnostic fill lighting does not represent a world-art acceptance pass. No candidate was promoted from these framing numbers.

## Saved state and next work

V452 and V456 have verified manifests/backups. Clean normal editor exit used no discard, PID217476 to PID219280; V460 verifies exact saved graph hashes, default-off switches and every protected content/project hash. V461 verifies the reopened runtime chain. The editor is clean, no PIE, review cap 30. V432 production hashes, camera assets, recovery/Enviro candidates, appearance, worlds, vendor files, project settings and user saves are unchanged in this block.

Local evidence under `Saved/CodexRehab_20261201`: all thirteen recordings V447/V448/V449/V450/V453/V455/V457/V459/V458/V454/V461/V462/V463; `mantle-lifecycle-results-v460.json`; `mantle-pre-reopen-v460.json`; `mantle-clean-reopen-v460.json`; `saved-camera-review-v464.json`; `input-scale-v464.json`; `look-input-review-v464.json`; `video-v462.*`; inspected native frame sheets; `saved-mantle-lifecycle-v452-*.dsl`; `saved-mantle-controller-v456.dsl`; `editor-state-v464.json`; and `checkpoint-hashes-v464.json`.

Next implementation priority moves to independent physical reactions: evaluate visible/driver ground contact and protection during actual falls/get-up, and distinguish brief recoverable disturbance from full collapse. Preserve the demonstrated traversal ownership gains. Mantle's remaining work needs a feasible source-phase palm/support solution, not another longer fixed-wrist clamp. Real hand contacts in house/forest, sustained ladder controls and full-speed camera/motion review remain separate open queues. EndPlay/component destruction, airborne recatch, input buffering/expiry, moving supports and broader runtime regression are not closed by these tests. The user's exact W-held physical-fall trigger remains OPEN; V432 fixes the separately proven floor/CT recurrence.

Only original analysis is published. No third-party source/assets or raw NoAI content is uploaded; Bridge latest is unchanged.

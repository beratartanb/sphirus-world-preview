# SPHIRUS V446 — Saved traversal ownership and interruption recovery

2026-12-03. **The rehabilitation is incomplete; all six phases are OPEN.** V432's production floor-trip correction is preserved. This checkpoint advances standing jump/catch/mantle control in isolated, default-disabled Blueprints. It does not promote the mantle to production or certify its visual contacts.

## What now runs without the Python mantle pilot

`/Game/Sphirus/Test/CodexRehab_20261201/Traversal/AC_RehabLedge` now contains the mantle transition, support query, bounded update, and exit. `BP_RehabLedge.GR_TravTry` routes the second Space input to that owner and consumes duplicate Space during the owned action. The existing owner still handles the ballistic jump/catch; no running approach is required in the tested 205 cm fixture.

Translation remains with the existing Character Movement Component and the one existing Motion Warping component. The saved implementation reuses `A_RehabCorrectedMantle` and the paired freehang clip; it does not create a new animation, movement component, rig, or camera. Capsule collision stays QueryAndPhysics. The support actor is never ignored and the mantle does not teleport the character. The earlier as-you-hang load-transfer mechanism is inactive during the mantle because its claim has ended.

The new `RehabMantleEnabled` switch defaults false. Existing hang/input counter defaults remain false. Normal test Python supplies inputs, activates this explicit isolated switch, and reads telemetry; it no longer owns montage/warp setup, capsule movement, or the mantle exit. The old `mantle_runtime_v312.py` pilot is disabled in every new case.

The surface/standing-room query must pass and match the actual caught support. A conservative source-root warp envelope rejects incompatible target displacement. During the move, changed/destroyed support, montage replacement, timeout, disabled ability, early backward input, and lack of progress have explicit exit branches. Only the normal and specified interruption cases below are runtime verified; the presence of other branches is not a test result.

## Support and control return

The support function uses the installed UE5.9 CMC `K2_FindFloor` result, verifies the same walkable support component, traces beneath both visible MetaHuman feet, checks ankle offsets and a pelvis/torso support proxy, and requires 0.1 seconds of accumulated stable results. It uses actual collision queries, not the fixture actor's axis-aligned bounds.

This is still a **support proxy**, not evaluated skin, cloth, true centre-of-mass, or universal earliest-safe-release proof. The first qualifying support sample and the confirmation interval are retained separately in `saved-mantle-results-v446.json`. The recorded response figures below begin at the confirmed handoff, not at the first possible contact.

In V443, held D became effective one sample interval after the owner released movement: **33.33 ms at actual 30 FPS**. In V439, it became effective one sample interval later: **22.68 ms at actual 44.90 FPS**. The recorder requested a 60 FPS cap for V439; it did not achieve 60 FPS. V439 observed the named warp target during the action and confirmed its absence after release.

## An independently reproduced ownership bug

The first saved version carried a flawed assumption from the Python pilot: any foreign montage was treated as if another system had also acquired movement ownership. V440 injected a root-motion-disabled foreign hang montage without writing the movement mode. The mantle stopped owning the action but left its own `Flying` mode and motion state behind. The character rose more than 10 m during the seven-second test.

This is a controlled failure in the isolated candidate, **not a reproduction of the user's exact production W-held falling bug**. It is separate from the floor/CT recurrence fixed in V432.

V441 corrected `RehabFinishMantle`: a foreign montage alone no longer prevents relinquishing the still-owned Flying mode. It stops the owned movement, enters Falling for unsupported exit, and restores its rotation settings only when its Flying mode remains. It does not stop the foreign montage. A changed external movement mode or active FL state is preserved.

V442 repeated the same foreign-montage test. The owner released one sample interval after injection, entered Falling, landed, and retained the foreign montage. V444 additionally supplied an explicit external `MOVE_NONE` transition; the exit preserved that mode and the foreign montage. Neither result is inferred from compilation.

## Runtime matrix

All nine recordings have no recorder error, cleanup error, or bounded Blueprint runtime-log error. The version number alone is not the build: V435/V437/V438/V440 use the first V434 build; V442/V444/V443/V439/V436 were executed after V441.

| Case | Actual samples / FPS | Observed outcome |
|---|---|---|
| V435 | 269 / 29.98 | Standing jump → catch → second Space → mantle → supported Walking; held-direction response one sample interval |
| V437 | 269 / 29.98 | Repeated normal path with synchronized rendered video |
| V438 | 210 / 29.99 | Early backward input cancels into Falling; ends Walking with state and lock cleared |
| V440 | 210 / 30.00 | **FAIL retained:** foreign montage left old Flying mode; unbounded-looking upward drift during this window |
| V442 | 210 / 30.00 | Same fault after V441: Falling in one sample interval, landed; foreign montage retained |
| V444 | 210 / 29.99 | Explicit external MOVE_NONE retained; own mantle state cleared |
| V443 | 270 / 30.00 | Normal path still works after the exit correction; one-sample direction response |
| V439 | 403 / 44.90 | Same normal path at higher measured rate; one-sample response and actual warp-target cleanup |
| V436 | 270 / 30.00 | Candidate OFF: existing catch/hang remains; second Space does not secretly invoke a Python mantle; zero mantle starts |

The normal runs deliberately keep D pressed after handoff. The character subsequently walks off the finite platform and reaches the lab floor; final ground height is not mistaken for a failed climb. The OFF run intentionally remains hanging before disposable-pawn cleanup; it is not claimed to complete a mantle.

The foreign-montage and external-mode cases are explicitly injected faults. The older generic per-row probe description does not describe those injected events; their options and event records do. Ordinary normal runs have no Python movement/exit controller.

## Visual result: still not accepted

`video-v437.mp4` retains 503 native rendered frames, zero drops, 16.939 seconds, and 29.695 recorded FPS. Consecutive frame windows around t=3.0 and t=5.3 were extracted; the first sheet from each was inspected. These are selected native frames, not a claim of full-speed playback review.

The start of the climb visibly lacks convincing palm/edge support, and the leg/wall relationship needs proper surface and skin review. The retained initial-contact fade does not implement the full palm roll, slide, load transfer, or later right-hand contacts identified in V354–V358. The standing exit appears in the selected window, but that does not validate the entire movement.

**Full-mantle visual acceptance: FAIL/OPEN. User acceptance: PENDING. Production promotion: NO.** Runtime control ownership is a concrete gain, not a substitute for anatomy or gameplay camera quality. No smaller joint-angle tuning was used to conceal these defects.

## Safety, files, and remaining work

The V434 and V441 manifests contain verified backups. The first apply stopped on an unsupported generic Transform constructor before saving; the next stopped because a tuple was not a valid Rotator pin value. Native `MakeTransform` plus `MakeRotator` resolved the bounded construction issue. Only the known unsaved candidate was resumed; no production or vendor asset was reloaded/overwritten.

Current saved changes are confined to the isolated traversal component and pawn. The V432 production parent, character appearance, animation assets, retarget gains, recovery/camera/Enviro candidates, level, saves, and project configuration remain protected. The editor has no PIE, no dirty content/maps, defaults disabled, and the review cap restored to 30 FPS. **A clean reopen of this new mantle candidate remains NOT_TESTED**; the V432 production correction has its own completed clean-reopen proof.

Local evidence under `Saved/CodexRehab_20261201`: `saved-mantle-v434.dsl`, `saved-mantle-v434-pawn.dsl`, `saved-mantle-exit-v441.dsl`, `saved-mantle-final-v446.dsl`, all nine `player-pose-isolated-*-saved-mantle.json` runs, `saved-mantle-results-v446.json`, video/alignment/frame sheets, `editor-state-v446.json`, and `checkpoint-hashes-v446.json`. The gated jobs and failed apply records are retained.

Next bounded work: test the saved owner against destroyed/moving support and obstructed progress, then lifecycle/unpossess and consecutive actions; perform clean-reopen verification before promotion. For the visible mantle, replace the failed fixed-wrist assumption with source-phase surface/palm ownership, or choose a physically feasible source/contact architecture. Do not simply prolong the same wrist clamp. Real house/forest geometry, actual action-camera review, jump buffering, full physical balance, and final motion acceptance remain OPEN. Independent physical reactions, camera and EnviroSense retain their own active work queues.

Public upload scope is original analysis only: no third-party animation/mesh/Blueprint sources, binaries, or NoAI raw content. Bridge latest is unchanged.

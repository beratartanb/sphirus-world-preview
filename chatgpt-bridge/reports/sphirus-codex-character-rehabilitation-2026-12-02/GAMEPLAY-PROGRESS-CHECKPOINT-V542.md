# SPHIRUS V542 — camera path ownership and reliable test timing

2026-12-03, UE 5.9.0-60738873, active `sphirus_UE59`. **all six phases are OPEN**. Only the isolated `Traversal/AC_RehabCamera` changed since V522. Production, character appearance, world files and saves were preserved. No feature was promoted or visually accepted.

## What caused the camera jump

The actual forest's PineTree03, foliage component 112 / instance 131, crossed the radial camera-boom path. In V526 the pawn moved 5.15 cm while the camera moved **147.98 cm relative to the pawn in 28.7 ms**; arm length changed from 258.86 to 111.02 cm. The view target and controller direction did not change. The native SpringArm collision flag was false because custom camera code had already contracted the arm.

V527 tested removing the old SafeFrac pre-contraction before the existing tight-space solver. V528 still jumped 117.46 cm. That candidate remains default OFF and unaccepted. Further small parameter tuning was not pursued.

## Alternative implemented and tested

V530 adds a dormant alternative inside the existing isolated camera component. While explicitly acquired, it owns camera-volume collision and the swept path from the previous eye position, instead of chaining radial boom contractions. It bypasses the old tight/orbit solvers and legacy contraction, temporarily disables native radial-boom collision, checks a 12 cm camera volume, evaluates actual body visibility and bounded candidate positions, and sweeps every final move. The existing player controller, Camera Manager and SpringArm remain. Release restores native collision.

V531 exposed a genuine implementation failure: ending exactly on a sweep contact point caused 63 initial-overlap samples and a stuck camera. V533 adds a checked 1 cm stand-off and a swept tangent slide. No forced escape through geometry was added. V534 then measured:

- 214 samples at about 28.84 actual samples/s, no fixed timestep.
- No initial overlap or camera-probe overlap; two moves encountered geometry and resolved.
- All 185 inspected active samples had a valid candidate; maximum relative eye step was 7.72 cm. The 148 cm snap did not recur in this case.
- The controller yaw remained unchanged without look input.

This is a narrow technical gain, not general camera acceptance. No-video V526/V534 and video-recorded candidates run at different rates; raw per-frame counts must not be compared as if FPS were identical.

## Composition and input results

Actual EnviroSense hand contact was missing from the existing action-framing condition. V536 adds a default-OFF contact condition using the current left/right ES weights, reusing the existing composition state.

V537 retained all six body landmarks in frame in 43/43 contact, 33/33 departure and 59/59 settling samples. Contact FOV was roughly 65–81 degrees, compared with 90 previously. However, the camera-to-contact-hand trace was blocked in **40/43 contact samples**, versus 4/61 in the tighter V534 view. The broader body framing is a tradeoff, not an overall PASS. Actual leaves also obscure the rendered view. Contact visibility, narrow interiors, ladder and traversal regression remain OPEN.

V539 combined walking with yaw/pitch input: 42/42 injected controller inputs affected both controller and camera on the next sample, maximum observed interval 40.22 ms. Automatic yaw/pitch offsets stayed unchanged during those look samples. There was no observed camera overlap and the lease/input/settings cleanup passed. This is scaled controller injection at about 28.99 samples/s, not hardware latency or a 60 FPS test.

## Test efficiency correction

Cold reopening did not cure low-rate tests. `EditorPerformanceSettings.bThrottleCPUWhenNotForeground` was true. Temporarily disabling only that flag during a bounded test changed the same scene from roughly 3 samples/s in V525 to 31.11 in V526. The source-verified reflected setter changes memory without PostEditChange or SaveConfig; the harness restores the original flag on completion/error and checks existing EditorSettings.ini hashes. Rendering quality and streaming budgets were unchanged.

RAM/VRAM pressure and recording overhead still exist. The V522 memory-pressure finding was real, but it did not establish memory as the sole cause of low FPS. Future tests must record background-throttle and capture conditions. The CUA window inventory timed out; no UI settings were changed through it.

## Evidence and remaining limits

Local evidence under `Saved/CodexRehab_20261201/`: `camera-jump-v524.json`, `house-enviro-v525-camera-path-probe.json`, `camera-collision-owner-v529.json`, `camera-temporal-results-v532/v535/v538.json`, corresponding ownership files, `camera-look-v540.json`, `camera-state-v541.json`, and `checkpoint-hashes-v542.json` (379 entries). Saved graph revisions and four verified manifests identify the isolated edits.

Videos V523, V528, V531 and V537 were retained. Of the 24 native frames extracted per reviewed case, only the first 12-frame sheets for V523, V531 and V537 were inspected in this checkpoint. Full-speed playback and remaining sequence coverage are NOT_REVIEWED. The later videos average about 21–24 FPS; they do not meet 30/60 FPS visual acceptance. V531 showed cropped upper body/head; V537 retained the body but still obscured the hand. User acceptance is PENDING.

V541: no PIE or dirty content, new camera flags default OFF, background throttle restored true, production/world hashes exact. The house's known load-generated memory dirt remains unsaved; no house save or discard occurred in this checkpoint. Cold reload of the new camera is still pending. V533's first post-compile guard expected seven sphere traces rather than the actual six plus one line trace; the own dirty graph was inspected and saved after correcting that census, without replaying the installer.

Keep the isolated path-ownership gain. Do not promote it while contact visibility and broader regression fail or remain untested. Advance physical reaction/balance/protection work independently; camera completion is not its prerequisite.

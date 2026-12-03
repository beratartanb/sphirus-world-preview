# SPHIRUS V432 — Production floor-trip correction and control regression

2026-12-03. **The rehabilitation is not complete; all six phases are OPEN.** This checkpoint promotes one independently isolated cause of sustained movement. It does not promote the slide animation alternative, physical-recovery, camera, or EnviroSense candidates.

## Production change

Only `/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player`, event `GR_Contact`, changed on disk. The low obstacle ray's two endpoints now use `actor Z + 16 - current scaled capsule half-height`, replacing `actor Z - 70`. At the existing standing half-height of 86 cm, the result is identical. At crouched half-height 60 cm, the ray stays above the support plane instead of starting 7.85 cm inside the flat floor.

The initial constant made the floor produce a start-penetrating, zero-distance hit. The CT state machine treated it as a low obstacle, played an authored root-motion stumble, then detected it again after the 2.2-second state timeout. The previous V382b baseline reproduced seven false trips and seven root-motion montages, travelling 48.85 m after W release and still moving at the end of 16 seconds. In the isolated correction V383, false trips disappeared. V386/V387 had already established that a real 24 cm obstacle remained detectable.

This was a sensing error feeding an authored reaction loop. It was not evidence of an infinitely energised ragdoll. The earlier V380 rejection of sustained drift was misleading because its forced uncrouch ended the trigger; V393 preserves that correction. The user's exact W-held physical-fall trigger remains an independent OPEN question.

No movement coefficient, clip, database, retargeter, body shape, input binding, camera, vendor asset, world geometry, savegame, or project configuration was changed here. The separate V393 slide-database phase problem remains OPEN.

## Safe promotion and clean reopen

The current parent and its six isolated descendants were backed up under `Saved/Codex/SHME_V233_20261027/checkpoint/manifests/trip_production_v420.json`, with verified binary hashes. Before mutation, the read-only preflight matched all 73 V419 checkpoint hashes and saved current graph/default evidence.

After the bounded event edit and compilation, canonical source comparison verified that every other event/function was identical and the checked CT/FL/ST/SZ defaults were unchanged. All six isolated child graphs were also unchanged. Only the production parent became dirty and was saved. No unrelated package was saved.

The editor exited normally with `bDiscardUnsavedChanges=false`, after no-PIE/no-dirty checks. The same UE5.9 project, traversal-lab map, and existing `SphirusAnimationCompat` launch option reopened in PID 217476, replacing PID 216568. Disk-loaded source matched the corrected event and all other parent graphs. Protected production/candidate hashes changed only for the parent.

New parent SHA256: `381c0fd62fbd6489b3c284eee0dd8cc84f9caadb86edee06c15414fd10366fd1`.

Engine: `5.9.0-60738873+++UE5+Release-5.9`. Active project: `C:/Users/berat/Documents/Unreal Projects/sphirus_UE59`. The OneDrive project remains the preserved baseline and tool-authoring workspace.

## Actual production runtime tests

These tests use the real `BP_HybridA_Player` with `ABP_Sph_GASP` and `ABP_Sph_Body_GASP`, on the existing isolated lab floor. No test child was spawned and no alternative motion mapping was enabled. V422 onward includes an explicit live owner/class/hash receipt. All runs have no recorder error, no cleanup error, and no Blueprint runtime error recorded by the bounded log guard.

| Run | Input / purpose | Actual samples and FPS | Result |
|---|---|---|---|
| V421 | Run, crouch, release W at 2.25 s | 480; 30.00 | 0 false trips / montages; stopped at 4.157 s; remained stopped through 16 s |
| V422 | Keep W down after crouch, first run after reopen | 469; 29.20 | 0 false trips; sliding ended at 3.659 s; ordinary crouch walking at 165 cm/s thereafter |
| V423 | Reverse with S at 2.25 s, release S at 7 s | 479; 30.00 | 0 false trips; reversed and stopped at 7.406 s; no stale input or lock |
| V424 | Crouch with no movement input | 179; 30.00 | 0 trips; no translation |
| V425 | Jog into a real 24 cm obstacle | 298; 29.90 | Exactly one CT trip / authored montage; ended Walking, stationary and unlocked |
| V426 | Walk, stop, jump, change direction, crouch, walk, stand, jump again | 359; 30.00 | 0 false trips; both jumps entered rising flight two sample intervals after input; final state clean |
| V429 | Timing-control diagnostic | 479; 30.00 | Valid 30 FPS behavior only; external cap override was reset by recorder defaults |
| V429b | Same release case with recorder `fps_cap=60` | 723; **45.30** | 0 false trips; stopped at 4.019 s and remained stopped |

Both V426 jump responses were 0.066667 s at the measured 30 FPS. This is injected-input-to-first-recorded-rising-flight latency, not a human-perception or render-latency measurement. W-held forward travel after the slide is expected ordinary input-driven locomotion, not continued falling/sliding. A held-input case is not expected to end stationary.

These are real-time samples, not fixed-step simulation. V429b did not achieve 60 FPS; no 60/120 FPS result is claimed. No new physics force or earlier interruption window was introduced by this change.

## Visual evidence and limits

`Saved/CodexRehab_20261201/video-v421.mp4` retains 684 rendered frames, 29.755 recorded FPS, 22.988 seconds, and zero encoder drops. Alignment is recorded in the telemetry. Selected consecutive native frames around t=3.6 s were inspected from `v421-reaction-3p6-01.png`.

The unchanged slide pose/transition still lacks convincing weight and support. The separate start-clip reselection defect remains in the production database mapping. **Full slide visual acceptance remains FAIL/OPEN.** This checkpoint removes the false terrain-triggered recurrence; it does not certify the complete movement. Full-speed human review, skin/cloth contact acceptance, real house/forest routes, and general physical-fall acceptance remain untested here.

Technical, visual, and user verdicts remain separate. The narrowly scoped floor sensing regression is technically verified; user acceptance of these new results is PENDING.

## Tooling corrections retained

- The first preflight comparison accidentally compared Windows CRLF file bytes to in-memory LF text and stopped before editing. Byte integrity and normalised text equality are now checked separately.
- The gated runner is session-local. After reopening, a prematurely queued read-only job was not executed. Initialising the existing reviewed runner moved that job to `stale` through G1; a fresh job then passed. No stale mutation was replayed and no second MCP server was created.
- The V422 orchestration helper saw the JSON file before its write finished and raised a parser error. The completed gameplay recording is valid and was independently checked before PIE shutdown. The helper now waits for a fully parseable recording within its bounded timeout.
- The unchanged recorder sets `t.MaxFPS` from `fps_cap`, default 30. A pre-recorder console value is not proof of sampling rate. V429 is retained, correctly labelled; V429b uses the existing supported setting and reports measured 45.30 FPS.

## Evidence and next implementation

Local records: `trip-v420-preflight.json`, seven `trip-v420-before-*.dsl` files, `trip-v420-contact-after.dsl`, `trip-v420-promotion.json`, `trip-v420-clean-reopen.json`, `production-trip-results-v432.json`, the eight `player-pose-production-*-crouch-trip.json` records, live context receipts, video and manifest. `checkpoint-hashes-v432.json` binds the checkpoint. V430 initial analysis and the failed/stale job records are retained.

The editor is left with no PIE, no dirty content/maps, and the 30 FPS review cap restored. Current V419 EnviroSense and earlier PBIK, retarget, recovery, ladder, and camera candidates are preserved.

Next: move the stationary jump → catch → mantle → control-return pilot from Python test orchestration into the existing isolated traversal owner, retaining a single CMC/root-motion owner and explicit exit paths. The existing initial wrist transfer is not full-mantle surface/palm acceptance; do not promote the whole ability until contacts, cancellation, reach rejection, and gameplay camera pass. Continue physical reactions, camera, and real-world EnviroSense in their independent gates. This checkpoint does not close any complete phase.

This public document contains original analysis only. No purchased asset sources, binaries, raw vendor graphs, or NoAI source material are uploaded. Bridge latest is unchanged.

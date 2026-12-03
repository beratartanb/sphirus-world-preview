# SPHIRUS V522 — actual forest contact, camera integration and visible physics

2026-12-03. Active project: `Documents/Unreal Projects/sphirus_UE59`, UE 5.9.0-60738873. **all six phases are OPEN**. This checkpoint preserves isolated engineering gains; it does not accept a motion family or promote these candidates into the production pawn. User acceptance remains PENDING.

## Engineering decisions

1. Keep the proven ownership/retarget corrections. Do not spend another cycle fitting tiny joint differences while gameplay work waits.
2. Actual forest contact requires per-instance collision selection. Treating the foliage actor as one target is incorrect. Reuse EnviroSense's controller and ownership instead of adding another arm IK system.
3. Moving the hand-pose policy to the correct evaluation phase fixes a real one-frame mismatch, but does not fix the arm's contact approach. Do not mistake the former for anatomical acceptance.
4. Reuse the existing isolated action-camera component in the same hand-contact pawn. Frame inclusion alone does not establish visibility through leaves or a good transition.
5. A directly simulated visible body can remove the driver-to-visible physical-pose discrepancy. This remains a diagnostic architecture, not a production-ready fall/recovery system.

## Actual house and forest contact

V498 inspected 1,953 loaded actors, 563 large static-mesh surfaces and 38,580 instances. The only three Sensable components belonged to lab fixtures. The real wall and forest trunk used here were not registered.

All real-world tests used a temporary saved child of the production pawn. The original PIE pawn and its component ticks were quarantined then restored. Actual geometry stayed in place. Temporary Sensable registration, overlap flags and tags were restored; the editor world was never saved.

| Controlled comparison | Observation | Verdict |
|---|---|---|
| V501 unregistered wall / V502 temporary registration | 0 / 9 contact samples | Registration prerequisite proven; moving contact still penetrates |
| V506 prior hand ordering / V505 same-frame ordering | Prior hand-open weight matched the preceding ES weight in 252/252 samples; current-weight mismatch became zero | Timing fix proven in isolated child |
| Wall onset after timing fix | Wrist still crossed the actual wall by about 2.52 cm | FAIL; timing is not the whole-arm path solution |
| V509 unmarked foliage component | 98 overlap samples, no contact; 24 other unmarked components rejected | Eligibility guard proven |
| V512 refreshed overlaps + old query / V513 new per-instance query | 0 / 74 contact samples; 74/74 target checks hit the same real component and instance 131 | Narrow-trunk query root cause and isolated fix proven |
| Departure after tree contact | Right-hand weight returned below 0.01 in six samples, about 253 ms, then zero; walking continued | Release observed, not an immediate-release acceptance claim |

Saved isolated assets: `Hands/BP_RehabEnviro` and `Hands/AC_RehabEnviroSurface`, beneath `/Game/Sphirus/Test/CodexRehab_20261201/`. New flags default OFF. The former applies the existing hand policy after parent `GR_Contact`. The latter bounds instance candidates to 16, requires explicit component eligibility, and confirms the exact component plus `HitItem` with real traces. An instance origin only aims the query; it is not accepted as a contact point. A one-shot refresh reconciles overlaps that already existed before temporary registration.

Engine verification: `PrimitiveComponentPhysics.cpp` closest-point query does not pass an instance index into `GetBodyInstance`; this HISM returned -1. Actual complex traces correctly identified instance 131. The existing body-to-sensor diagonal also missed this narrow trunk. Both failures were reproduced before changing selection.

Actual visible hand-neighborhood skin was compared against radial complex traces on the same tree instance, with unchanged bones/game time around extraction:

| Case | Verified vertices | Minimum radial signed depth | Vertices deeper than 1 mm |
|---|---:|---:|---:|
| V514 right, default 0.5 cm clearance | 6,727/6,727 | -1.096 cm | 263 |
| V515 right, previously calibrated 1.75 cm clearance | 6,777/6,777 | -0.112 cm | 3 |
| V516 left, same 1.75 cm clearance | 7,889/7,889 | -2.137 cm | 398 |

The prior flat-hand calibration was reused once, not repeatedly tuned. **Left contact FAILS.** Diagnose the palm/arm frame and curved surface relationship; do not hide the defect with a larger universal offset. These measurements include nearby forearm vertices and are radial collision-surface depth, not complete Euclidean penetration, WPO/render geometry or self-contact proof.

## Existing action camera in the actual world

V517 adds a dormant installation function to the isolated Enviro pawn. It replaces its camera component with the existing `Traversal/AC_RehabCamera`, transfers required references/settings and preserves one camera component, the same SpringArm and `BP_Sph_CameraManager`. The visible body, camera and arm use the existing verified PostPhysics prerequisite method. No new camera algorithm or manager was introduced here.

V518 stock versus V519b existing composition/hand-envelope/coupled-aim bundle:

| Phase | Stock | Candidate |
|---|---:|---:|
| Departure: right hand inside screen | 7/19 | 18/18 |
| Departure: all six body landmarks inside screen | 0/19 | 9/18 |
| Settled: all six body landmarks inside screen | 0/40 | 20/20 |
| Contact: camera-to-right-hand trace blocked | 22/22 | 27/27 |

Framing improved, but the target remains occluded during contact and nearby leaves obscure the rendered image. Candidate departure FOV remained roughly 80–90 degrees. A closer/higher transition is visible in the reviewed sequence. Actual presentation timestamps place all 24 reviewed frames before pawn cleanup; it cannot be dismissed as a cleanup artifact. Transition diagnosis remains OPEN.

These late runs experienced memory pressure: 666,324 KiB physical RAM free of 33,161,600 KiB, editor working set about 16.7 GB and visible video-memory exhaustion warnings. Recorded rates were only 14.60 and 10.19 FPS. They are **not healthy performance, latency or 30/60 FPS acceptance tests**. No streaming budget was increased. The clean session repetition is the next test.

Video alignment was corrected to wall-clock time: in V519b game time 2.798 s corresponded to elapsed wall time 4.311 s. Native presentation timestamps were inspected rather than assuming constant frame duration. Consecutive-frame strips from V502, V513 and V519b were reviewed; full-speed playback remains NOT_REVIEWED. No visual PASS is claimed.

## Visible physical-body experiment retained from V497

The installed editor helper is v20; Development Editor, Development and Shipping targets built. That is not packaged-runtime validation. Its guarded helper creates a test-only `Physics/PHYS_RehabVisibleContact` by replacing the copied head geometry with a cooked 80-vertex convex. The other 20 bodies, body properties and every constraint remain equivalent to the source. Source PA and character meshes are untouched. The candidate is unassigned to production.

A real low-obstacle fall was used to isolate ownership: stop driver simulation and movement, then simulate the visible Manny body alone with Face ordered after it. This removes the measured visible-head/physical-head discrepancy, which reached about 18.58 cm in the driver-owned comparison. Initial per-body velocities are approximated from the driver pelvis; no production get-up/control-return architecture is supplied by this experiment.

Visible face/head skin versus ground:

| Run | Configuration | Minimum depth |
|---|---|---:|
| V486 | Driver-owned original | -1.744 cm |
| V488 | Visible-owned original shape | -2.388 cm |
| V492 | Visible-owned copied head convex, default Chaos margin | -0.928 cm |
| V494 / V495 | Convex created with temporary zero margin | -0.107 / -0.104 cm |
| V496 | Repetition with diagnostic side camera | -0.715 cm |

The improvement is not a stable 1 mm contact result; resting poses and trajectories differ. The temporary creation-time CVar was restored to -1 in `finally`, never saved as project policy. Avoid further tiny-parameter chasing. V496's 48 consecutive diagnostic frames show an unprotected face-down fall; active hand protection and natural recovery are still missing. Its roughly 28.9 FPS recording is not a 30/60 FPS gameplay-camera acceptance test.

## Evidence and preservation

Evidence root: `Saved/CodexRehab_20261201/` in the active project. Main records: `real-world-results-v520.json`, `video-timestamps-v520.json`, `tree-skin-v514-tree-skin.json`, `tree-skin-v515-tree-clearance-right.json`, `tree-skin-v516-tree-clearance-left.json`, per-run `house-enviro-*.json`, retained `video-v502/v505/v510/v513/v518/v519b` files, the V497 physics records, and `checkpoint-hashes-v522.json` (286 entries). Original reports contain no third-party source assets.

V521 compared all V497 content hashes: only the two isolated hand assets changed. Production, appearance, source meshes, uproject and both protected house-map files were exact. **No production change since V432's verified crouch obstacle-ray correction.** All content was saved; only known load-generated house construction dirt was discarded at editor close. Six pre-existing Calysto lake-construction errors were recorded separately. No user world changes were discarded.

V522 clean reopen: PID 189588, actual house, no PIE, no dirty content. Saved graphs and default-OFF flags read back; the new physics asset exactly matched V490 after cold loading; Chaos margin override was -1. Cold runtime camera/contact repetition was still pending at this checkpoint. Failed V503 stationary-contact and V519 recorder-property attempts remain invalid evidence, with cleanup verified.

Next work: fresh-session frame-correlated camera/contact reproduction, then actual occlusion/transition and whole-arm contact corrections; preserve independent standing-ledge, traversal handoff, ladder and physical protection/recovery work. Do not promote these candidates while their visible failures remain. All six phases stay open.

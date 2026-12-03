# V419 — Real house-surface sensing and visible-arm reach

2026-12-03. Active `sphirus_UE59`, UE 5.9 CL 60738873. **all six phases are OPEN.** This checkpoint advances EnviroSense independently of retarget, traversal, physical reactions and camera. It does not certify a finished character or general environmental hand contact.

## Concrete result

The existing sensing component now has an isolated, saved subclass that selects an actual reachable surface using the visible MetaHuman shoulder, instead of treating a sensor-position query as an anatomically valid wrist target. The same existing hand IK, hand-pose policy and final obstruction trace remain responsible for the result. No production or vendor asset was changed in this checkpoint.

The test uses the real project-owned house mesh `SM_Architecture_BR_ROOF_AND_BALCONY_BR_BalconyEastWeatherW_cd9464` from `/Game/SphirusHouse/Playable_R04/Meshes/Blender`, at its original scale, relocated into the isolated traversal lab. This is stronger than the earlier Cube/Cylinder fixtures, but **is not a test in the live house map or forest**.

## Verified roots and implemented alternative

1. Ordinary surfaces were not automatically eligible. The installed controller expects the `Sensable` tag plus `BP_DT_Cpmt_SensableObject`. Its inherited BeginPlay adds the tag. A native StaticMeshActor also needs overlap events enabled: V394c had no sensor overlap; V396b, with the same actual mesh and overlap enabled, had 190 overlapping frames and 187 allowed-contact frames. No new hand solver was needed for registration.
2. The actual house wall uses `CTF_USE_COMPLEX_AS_SIMPLE`, with no simple collision shapes. `GetClosestPointOnCollision` returned **-1** throughout. Installed `PhysInterface_Chaos.cpp:1189` skips non-convex shapes for this query. The vendor finder ignores this return value and compares the returned input point with the sensor point. Its later trace can still hit this particular wall; -1 must not be described as a valid nearest-surface result.
3. A successful trace is not reachable anatomy. At about 3 seconds in V412 OFF, the visible arm length was 51.44 cm but its target was 57.76 cm away. Actual wrist miss was 6.31 cm. Thirty of 182 settled-contact frames asked for a target beyond measured arm length. V411 ON had zero such targets in 159 settled frames; the corresponding target was 34.90 cm away and the wrist reached it.
4. `AC_RehabEnviroSurface` is a true child of the installed controller. `RehabReachableSurface` defaults OFF. Simple collision queries use the visible shoulder; invalid queries use an actual collision trace, surface-plane projection and a second component-matched trace. The candidate rejects points beyond visible arm length minus 1 cm. An invalid selection returns failure before an array access. Its scope is ordinary surface touching; walking-hand/override-target modes need their own compatibility tests.
5. The first candidate's broad search direction came from the animated shoulder toward the sensor. V407b/V409 exposed a feedback problem: as the shoulder moved, the ray became nearly tangent to the wall and stopped short. V410 keeps the broad search in the character/sensor frame and uses the visible shoulder only for the final surface/reach calculation. V411/V418 retained contact through all 84 sampled stationary frames from 2.6–5.4 seconds. This was an owner/reference-frame change, not repeated angle tuning.

Saved isolated assets:

- `/Game/Sphirus/Test/CodexRehab_20261201/Hands/AC_RehabEnviroSurface` — V400/V410 finder and invalid-selection handling; default OFF.
- `/Game/Sphirus/Test/CodexRehab_20261201/Hands/BP_RehabEnviro` — V403/V406 explicit runtime installer. It preserves bone/axis configuration, retires the previous controller and its four owned helper actors, and leaves exactly one sensing controller. The installer is not called by default.
- Existing `ABP_RehabEnviroFlat` and per-hand context policy are reused without an AnimGraph change.

## Surface measurement changed the verdict

CPU evaluated LOD0 skin was compared against the actual wall's render triangles. The convex-halfspace analyser first verified that the complete fixture mesh satisfies its convexity assumptions. These snapshots stop the run after capture and are **not performance or full-motion evidence**; no morph, cloth, WPO or self-collision claim is made.

| Snapshot | Existing surface-distance data | Minimum signed skin distance | Vertices more than 1 mm inside |
|---|---:|---:|---:|
| V397 old selection, left | 0.50 cm | +2.795 cm, floating | 0 |
| V413 reachable selection, left | 0.50 cm | -0.989 cm | 229 |
| V415 reachable selection, right | 0.50 cm | -1.097 cm | 263 |
| V416 calibrated selection, left | 1.75 cm | -0.021 cm | 0 |
| V417 calibrated selection, right | 1.75 cm | -0.059 cm | 0 |

Making the wrist reachable exposed the next real fault: the existing sphere-centre-plus-clearance target did not account for the chosen flat hand's visible thickness. One calibration was derived from both measured hands: 0.50 + max(0.989, 1.097) + 0.15 cm clearance, rounded upward to 1.75 cm. Only the existing sensing-data field on the **temporary fixture** was changed; no mesh proportions, finger joints, vendor defaults or new IK layer were changed. Residual sub-millimetre intersections are disclosed; they were not pursued with another round of parameter adjustments. This calibration is not certified for arbitrary poses, curved bark, garments or LODs.

## Runtime and visual evidence

- V411 ON / V412 OFF: same saved V410 build, 239 rows each, about 30.03 actual FPS. OFF reproduces the earlier V398/V408 result. ON has zero unreachable settled targets and zero ignored-input frames. The harness intentionally releases W on the first actual contact; ON/OFF release differs by about one frame, so the final capsule positions differ by about 6 cm. Fine joint differences are not treated as a matched-pose comparison.
- V414: an unmarked blocking object between player and wall gives 66 overlapping wall frames and **zero allowed contacts**. Existing obstruction protection is retained.
- V418: calibrated candidate, 239 rows at 30.026 actual FPS, 164 allowed frames, 159 settled frames, zero unreachable targets, 84/84 stationary contact frames and zero ignored-input frames. Final alpha is zero. The late loss of contact near 7.31 seconds still needs a geometric edge/coverage audit; it is not counted as a proven intentional surface departure.
- Retained videos V397/V398/V411/V418 contain 502/506/505/503 encoded frames with zero encoder drops. V397 is the snapshot run; its recording is not a complete movement cycle. V398/V411/V418 are continuous front diagnostic views, with explicitly temporary fill light, not accepted gameplay-camera evidence.
- Inspected consecutive native-frame sheets: V397 2.5s sheet 01; V398 6.0s sheet 01; V411 2.5s sheet 01; V418 2.5s sheet 01 and 6.7s sheet 02. The final hold has a more relaxed bent elbow than the overextended earlier pose. Contact withdrawal is visible. These observations **do not claim full-speed playback review**, palm-pad close-view acceptance, natural release timing or complete visual PASS.

Technical verdict: isolated registration, reachable targets, single ownership and obstruction handling verified for these cases; conditional skin improvement measured. Visual: **REVIEW_REQUIRED**. User: **PENDING**. General EnviroSense integration remains OPEN.

## Failed tests and tool lessons retained

- V394 used a close camera restricted to the stationary harness and stopped before measurement. V394b placed a native actor's root mesh at the origin and used positional Rotator arguments incorrectly; exclude it. V394c validates transform but intentionally lacks overlap generation.
- V396 used an unavailable Python setter name. UE5.9 exposes `generate_overlap_events` as a read/write property, not `set_generate_overlap_events()`.
- V400 initially omitted function-graph creation; the unsaved candidate was completed using `BlueprintToolset.add_function_graph`, then compiled/saved. V403 initially supplied a hidden DestroyComponent argument; the supported Blueprint node handles it implicitly.
- V401 incorrectly asserted the return of Python `destroy_actor()` (None). V401b then exposed the material tool limitation: **ActorToolset.add_component on a live Blueprint pawn reruns construction**, preventing the controller's helper actor spawns and producing Accessed None errors. That method was abandoned. The saved runtime `AddComponentByClass` Blueprint node, already used in the camera/traversal candidates, is used instead; never call Actor.AddComponentByClass manually from Python.
- V404/V407's configuration guard falsely compared Vector string representations containing memory addresses. V404b also tried an instance edit on a defaults-only property. The final installer copies configuration through Blueprint Set nodes; verification compares exported struct values, not wrapper addresses. Failed runs are not gameplay evidence.
- Plain Blueprint DSL Read does not support AnimBlueprint; use graph inspection APIs. No broad AnimBP/CDO reflection was used. No editor crash occurred.
- Automatic approval review rejected the initial unbacked active-tool overwrite. The preparer was changed to SHA256-check the current recorder, retain and verify a unique backup of every overwritten tool/options file, and refuse concurrent changes. The safer operation was then approved; no user confirmation is pending for it.

## Preservation, evidence and next steps

`Saved/CodexRehab_20261201/enviro-world-results-v419.json` holds the measured comparisons; `enviro-skin-results-v397/v413/v415/v416/v417.json` hold surface results. Native videos, pose rows, failed runner jobs and local source/DSL evidence remain local. `editor-state-v419.json` and `checkpoint-hashes-v419.json` record the clean editor, disabled defaults and protected asset hashes. Manifests `enviro_surface_v400`, `enviro_installer_v403`, `enviro_installer_v406`, `enviro_surface_v410` bound all asset writes. V393 production, physics, retarget, traversal and camera files remain unchanged; only the isolated Enviro pawn and new controller differ. No Bridge latest pointer or third-party asset is published.

Next Enviro work is actual HISM/tree collision and per-instance eligibility, a real house/forest route, close palm/finger review and late edge-release coverage. HISM limitations were inspected in installed source but **not runtime-tested** here. Do not apply `Sensable` to an entire foliage owner containing grass and unrelated meshes. Full production hand integration is not promoted.

Do not hold the other five phases behind this work. Preserve the current candidate and advance the independently verified crouch/floor trip-ray correction through its production safety/regression gate. The broader W-held physical-fall report, balance/protection, mantle surface-relative grip transfer, ladder geometry and action-camera occlusion remain OPEN under the prior checkpoints.

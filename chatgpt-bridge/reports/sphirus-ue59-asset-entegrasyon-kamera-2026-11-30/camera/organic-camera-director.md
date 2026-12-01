# SPHIRUS Organic Cinematic Camera Director — architecture decision (2026-11-30)

Status: DESIGN + AUDIT. Nothing in this file is implemented unless the "State" column says so. Runtime truth must be re-read in the editor
(owner `/Game/Sphirus/Player/Camera/AC_Sph_Camera`, component `SphCamera` on `BP_HybridA_Player`).

## 1. Evidence used
- Black Eye V2 2.0.7 source audit: `Docs/AssetRegistry/research/black_eye_v2_capabilities.md` (every claim cites a header).
- Camera history: single owner `AC_Sph_Camera` since 2026-11-12 (composition from a normalised head target, station context contract
  CtxBegin/CtxHit/CtxEnd, work framing, resonance envelope, comfort panel `WBP_Sph_Comfort` / `SG_Sph_Comfort`), round 17 Black Eye
  shakes + step bob (`BE_*`, `SB_*`), round 18 cine lens, round 25 climb framing (`CL_D/CL_Z/CL_K`).

## 2. Decision: who computes the final camera
**`AC_Sph_Camera` stays the only authority for the final camera transform, FOV and lens values** (Final Camera Evaluation). Black Eye is
used for what it adds without taking that authority.

Why not make `ABlackEyeCameraManager` the PlayerCameraManager now (audit facts):
1. Its `DoUpdateCamera` never calls `ApplyCameraModifiers` / the base update: every engine camera shake (the Black Eye shake assets the
   project already plays, landing/step pulses) and every `UCameraModifier` would stop affecting the view.
2. Black Eye cameras write control rotation every frame by default (`bSetControlRotation`), and the orbit camera binds its own look
   input without DeltaTime scaling and recentres behind actor facing. That creates exactly the camera -> movement-direction feedback the
   brief forbids, and frame-rate-dependent gamepad look.
3. Follow / LookAt / Collider components only work on Black Eye camera actors, so they cannot replace the spring-arm rig on the pawn.
4. Orbit collision is basic (instant pull-in, 100 cm cap, probe to mount, no line of sight) — weaker than the existing anticipation
   sweep + initial-overlap fix.

What Black Eye is adopted for (staged, each stage needs its own test before the next):

| Stage | Black Eye feature | How, without a second authority | State |
|---|---|---|---|
| B0 | Shake assets (handheld, impacts) | already played by `AC_Sph_Camera` through the engine shake path | IN USE (round 17) |
| B1 | Save in Play tuning tool | editor-only, for tuning BE camera actors used in B3 | NOT STARTED |
| B2 | Gameplay-tag blend lists (data asset) | read by `AC_Sph_Camera` as the transition table per state pair (blend time, curve) instead of literals | DESIGN |
| B3 | BE camera actors + composition/dead zone/dynamic zoom for interaction & cinematic shots (mask inspection: mask + hands + face) | only after a test map proves the BE manager can run with `PlayerCamera.CameraClass = None`, `bSetControlRotation = false`, the pawn registered through `ICameraWithTagAndPriority`, and engine shakes re-applied (or not needed during those shots) | NOT STARTED — needs isolated test (L_Sph_CamTest) |
| B4 | Sequencer camera-cut blending through the BE manager (adaptive cutscenes) | same prerequisite as B3 | NOT STARTED |

If B3 fails its test (shakes lost, control-rotation fight, frame-rate look), interaction shots stay inside `AC_Sph_Camera` profiles.

## 3. Layer model inside the single owner
One evaluation per frame, in this order; each layer writes a delta into a shared `CamDesire` struct, never the camera directly:

| # | Layer | Inputs | May write | Priority / blend rule |
|---|---|---|---|---|
| 1 | Gameplay Context Reader | station Ctx*, SF interaction target, narrative flags, resonance state | context tags | — |
| 2 | Character Motion Reader | capsule velocity/accel, yaw rate, vz, landing severity (OnLanded speed), CT/LS/FL states, effort, gait | motion signals (filtered, dt-independent) | — |
| 3 | Environmental Awareness | 5-8 throttled probes (left/right/up/back openness, ceiling, drop ahead) | space class (corridor, room, forest dense/open, shore, edge) | hysteresis 0.3-0.5 s |
| 4 | Camera State Director | 1-3 | weighted active states (several at once: base + space + action + mood) | per state: priority, enter/exit thresholds, min dwell |
| 5 | Organic Follow | pelvis/chest filtered target, head target | pivot, follow lag per axis | base layer |
| 6 | Momentum Response | accel, braking, yaw rate, landing | pivot inertia offsets (spring-damper, critically damped) | additive, capped |
| 7 | Predictive Look-Ahead | input dir, velocity, predicted path, nav/interest points | yaw/pitch bias | yields to player look input (fade out on input, fade back after idle) |
| 8 | Dynamic Composition | state framing (screen pos of head/hands/target) | offsets, distance | per-state target with dead zone |
| 9 | Traversal Camera | climb/hang/jump/landing states | distance/height/pitch per traversal state | overrides 5/8 while active |
| 10 | Interaction Camera | station kinds, inspection target | framing target set, shoulder | overrides 8 |
| 11 | Cinematic Lens | state lens profile | FOV, focus distance, aperture | blended by the director weights |
| 12 | Psychological Camera | fear/stress/effort/resonance | micro optics (focus drift, tiny FOV breath, perspective squeeze) | capped by comfort settings |
| 13 | Black Eye bridge | B2 blend table, B3/B4 shots | blend params / shot handoff | per stage table above |
| 14 | Final Camera Evaluation | all desires | spring arm length/offset, camera FOV, PP lens | ONE writer; collision last |

Rules: no layer reads its own output from the previous frame except through its filter state; all smoothing is exponential with
`1 - exp(-k*dt)` (frame-rate independent); player look input always wins over 7/8 within the same frame; no layer sets control rotation.

## 4. States the director must cover
Base: Relaxed Idle, Indoor Walk, Outdoor Walk, Jog, Run, Sprint. Motion events: Acceleration, Braking, Sharp Turn, Reverse. Posture/
style: Crouch, Stealth Walk, Fear Walk. Air: Jump, Airborne, Light/Heavy Landing, Stumble, Fall, Ragdoll, Recovery. Traversal: Vault,
Climb, Ledge Hang, Wall Traversal, Wall-to-Wall, Ladder, Swimming, Narrow Passage, Wall Contact. Interaction: Object Interaction, Mask
Inspection, Story Interaction. Perception: Resonance, Hallucination. Cinematic Transition.
Each state = a row in a profile data asset (distance, height, shoulder, FOV, look-ahead gain, damping per axis, blend in/out time+curve,
framing priority, lens, shake class, collision mode, player-input priority). Several rows active at once with weights.

## 5. Acceptance (from the brief, measurable)
Per-frame: position/rotation jumps (> 8 cm or > 2 deg in one frame without a cut), FOV rate, focus hunting, wall intersection, character
out of frame, auto-rotation while the player looks, state switches per minute, 30/60/120 FPS equality of curves (fixed-step replays),
GameThread cost of the camera tick. Visual: close-shoulder captures of arms/hips/feet, the house->forest->lake course recording.

## 6. Implemented state (2026-12-01, director v1 — `Tools/Anatomy_20261201/m_cam26_mcp.py`, saved manifest cam26)
All inside `AC_Sph_Camera` tick, inserted before the final CamWant / collision block; master switch `DS_On` (1), every term scaled by Reduce Motion.

| Layer (section 3) | State | What runs |
|---|---|---|
| 2 Motion reader | PARTIAL | speed, Accel, VzF (existing) + fall speed of the last airborne frame `DS_Vz`, look activity `DS_Look` (control-rotation rate > 10 deg/s) |
| 3 Environment | EXISTING | 5 probes -> `Open` |
| 4 State director | v1 | weights `DS_Cr` (crouch), `DS_Air` (falling), traversal kind `TravKind` 1 ladder/pole, 2 wall, 3 hang, 4 vault, 5 acrobatics, 6 paired (written by `BP_Sph_TravZone.CamKind`), blended by FInterpTo (clamped dt). No per-state data asset yet: values are literals in m_cam26 |
| 5 Follow | EXISTING | head-normalised pivot, LagPivot |
| 6 Momentum | PARTIAL | Kick (existing) + landing spring `DS_LandZ` (critically damped, kicked by fall speed, max 14 cm; no shake) |
| 7 Look-ahead | v1 (position only) | pivot lead toward travel `DS_LeadR` (+-14 cm) / `DS_LeadF` (-6..12 cm), fades with `DS_Look`; never writes control rotation |
| 8 Composition | EXISTING | HeadX / HeadY screen position |
| 9 Traversal | v1 | deltas `DT_L` / `DT_Z` / `DT_Y` (side offset reduction) on the generic climb framing (ClimbA: CL_D 70, CL_Z 40) |
| 10 Interaction | EXISTING | station contexts Ctx* |
| 11 Lens | EXISTING | FOV by speed, focus, aperture |
| 12 Psychological | EXISTING (resonance only) | fear / stress optics NOT implemented |
| 13 Black Eye bridge | B0 only | shakes; B1-B4 NOT started (manager audit unchanged) |
| 14 Final evaluation | EXISTING | one writer, collision last |

Measured (a_cam.py, lab map): crouch distance 167 -> 152 cm, air +16 cm, ladder 223 cm centred (side 23 -> 12 cm) and raised, rotation step <= 0.11 deg
per frame (no automatic rotation), landing dip 2.5 cm on a 48 cm jump. NOT done: per-state profile data asset, Black Eye blend lists / shot cameras,
fear / stealth states, sharp-turn / reverse states, 30/60/120 curve comparison, house-map calibration (ladder framing cuts the feet: DT_Z needs tuning).

## 7. Director v2 (2026-12-01, `m_cam27_mcp.py`)
- Profile = data on the owner: `CP_L / CP_Z / CP_Y` (7 entries by TravKind), `CS_L / CS_Z / CS_Fov` (5 entries: crouch, air, stealth, fear, sharp turn).
  Edit the arrays on `AC_Sph_Camera` (class defaults); no graph change needed for tuning.
- New weights: `DS_St` / `DS_Fe` from `Mood` (1 stealth, 2 fear; instance-editable hook, no gameplay writer yet), `DS_Turn` (travel-direction turn rate
  60..240 deg/s above 80 cm/s), `DS_FovAdd` (filtered FOV term).
- Measured: stealth 168 -> 140 cm, height 72 -> 59 cm, FOV 66 -> 64; fear 150 cm, FOV 68.6; ladder 247 cm centred, height 98; DS_Turn 0.6 on a 90 deg turn.
- Black Eye B2 (blend lists) evaluated and NOT adopted: no Blueprint-callable lookup, consumed only by the Black Eye priority stack (CHANGELOG).
- Still open: gameplay writer for Mood, hallucination optics beyond the existing resonance envelope, B3 / B4 shot cameras, house-map calibration by eye.

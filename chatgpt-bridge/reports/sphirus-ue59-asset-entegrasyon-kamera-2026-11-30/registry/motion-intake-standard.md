# Motion intake standard — every new clip / move family (2026-12-01)

Why this exists: on 2026-12-01 the pack moves (Ultimate Traversal, Parkour Animation Set 2) were wired in after a TECHNICAL check only (the clip
plays, the chain ends at the expected height). Measured afterwards: baked jump height on top of the physics jump, 38-170 cm root-base jumps between
chained clips, one frame of locomotion pose at every step, hands 12-19 cm off their contact, body 85 cm under the floor after a climb. None of these
is a skeleton defect; all come from clip conventions and from layers written for other clips. This checklist is mandatory before a clip is routed to
gameplay. Tools: `Tools/Anatomy_20261201/` (work dir `Saved/UE59Work/anat/`).

## 0. The chain (who changes the body, in order)
1. Clip on the driver skeleton (`SK_UEFN_Mannequin`; pack copies `SphT_*` / `SphP_*` / `SphU_*` / `SphG_*`).
2. Driver `ABP_Sph_GASP`: Motion Matching -> UpperBody slot -> DefaultSlot -> OffsetRootBone -> pelvis / spine / neck ModifyBone (SphBob, SphHipRot,
   SphSpineRot/Tr, SphNeckRot) -> FootPlacement -> LegIK (pulls feet to `ik_foot_*`: a clip without baked ik_foot pins both feet).
3. Visible `ABP_Sph_Body_GASP` (MetaHuman, 1 frame behind): RetargetPoseFromMesh (`RTG_Sph_UEFN_to_MH`, FK arms) -> finger overlays (HandOpenW,
   HandGripW) -> 28 additive ModifyBone (P* = posture channels from the pawn VI_* + ABP EventGraph terms, PJ_* air legs, PL_*/PH_Level landing,
   SpineRot / ClavRot / ChestRot breathing + effort, PPelvis) -> head LookAt -> reach IK (RAL/RAR) -> foot IK (FootA*) -> hand IK (LedgeA*/LedgeT*)
   -> palm rotation (PalmA*). Dump with `abp_chain.txt`; EventGraph expressions with `abp_expr.txt`.
4. Proportions (measured, `a_seg.py`): shoulder joints 25.1 cm apart vs 35.6 on the driver, thigh +5.4 cm, pelvis +4.5 cm, shoulder height +8.4 cm.
   FK arms therefore miss every contact by 12-14 cm (7 cm INTO the surface): contact poses must use the hand IK owner.

## 1. Skeleton / retarget
- Source skeleton and the retargeter used are recorded in the registry record. Left / right symmetric: `a_seg.py` segment errors of `_l` and `_r`
  within 3 deg of each other on a symmetric clip.
- `ik_foot_l/r` follow the feet in the driver copy (`audit` prints `ik_foot` vs `foot`).

## 2. Root convention (run `audit_clips.py`)
- CAPSULE CONTRACT (clips in Motion Matching databases, the capsule moves the body): lowest body point within -5..+10 cm of the root, pelvis within
  25 cm (xy) of the root, at every frame. Fix with `cap_norm.py` (moves the baked travel onto the root track; component pose unchanged; verified
  <= 0.01 cm). Never route an in-place clip with baked travel to a database.
- CHAIN CONTRACT (root-motion montages played one after another): the pose relative to the root must be continuous at each join, or the join gets a
  fix in `zone_data.py` (`FixK/FixV` "A>B", `A>END`). Exit clips must end with the body over the root (or carry an END fix).
- `enable_root_motion` True; no gap between montages (hold the last frame, blend the next in).

## 3. Family fit (the clip must mean what the input means)
- Compare candidates with shots + metrics before choosing (`run_loco.txt` shots, `a_loco.py`, `a_trunk.py`): plain jump, crouch, landing, walk are
  everyday motions; stunt clips (tuck jump, stealth crawl-walk) are separate abilities, not replacements. Record the decision in `registry.json`.

## 4. Contacts
- Hands / feet contact points come from the clip (`lab_sim.py` simulates the body path of a chain); geometry or motion warping is fitted to them, not
  to the root. Visible hands in contact moves: `TZ_W` (pawn) pins them to the driver hands; verify `a3.py` hand error <= 5 cm mean.

## 5. Layer ownership
- One owner per bone and state. While a traversal montage runs (`TZ_W`): posture channels 0, finger overlays 0, hand IK = driver hand.
  Airborne: posture 0 (air-leg layer PJ_* stays: A/B shots show it turns the hop into a stride leap). Crouched: posture 0, crouch constants VC_* 0.
  Idle: posture servo ON (A/B: off = sway-back).
- Before adding a correction, run the stage test: clip (B) -> driver in game (D) -> visible with the layer off (C) -> on (F). If C is already wrong, fix
  the clip / retarget / contract; if only F is wrong, the layer is the defect.

## 6. Exit / state cleanup (owner of the move restores exactly what it changed)
Movement mode (Walking when a floor is under the capsule), collision, ignore-move-input, montage (blend-out), capsule over the body, crouch state,
camera `TravKind` 0, zone flags (`Busy`, `Grid`, `Ending`). Check with `a_reg.py` END line and the `lab_test2.txt` battery (mode, crouched, pelvis
height over the capsule bottom).

## 7. Regression battery (after any change to clips, databases, pawn posture, zone player)
`lab_test2.txt` (72 zones: started, end mode WALK, not crouched, pelvis 70-100 cm over the capsule bottom) + `run_loco.txt` chains
(walk -> crouch -> stand -> run -> jump -> land -> sprint -> slide) with `a_reg.py`, `a_seg.py`, `a_sway.py` + natural entries `run_nat.txt`.
Report TECHNICAL results separately from visual / game-feel acceptance (user).

## 8. Additions (later on 2026-12-01)
- ROOT YAW CONTRACT: when the body turns, the root turns (`audit_yaw.py`: hip-line heading change vs root yaw change; fix `yaw_norm.py`, snap with
  `yaw_scale`). A clip that turns the body with a fixed root makes every later join 90-180 deg wrong.
- JOIN FIT: when the end pose of A and the first frame of B differ, look for the frame of B that continues A (`join_fit.py`) and enter B there
  (`OFFS` in `zone_data.py` -> FixT / FixS). If no frame fits (> ~35 cm with the contact limbs matched), the two clips are not a sequence: do not chain them.
- CONTACT OWNER ORDER for the visible hands: traversal (TZ_W) > ledge hang (LH_A*) > EnviroSense (ES_A*) > own wall touch (EN_*) > crouch.
  EnviroSense objects need the character within ~45 cm (sensor zones); the pack handrail's axis is the UP vector of its mesh.
- PHYSICAL TIERS on landing stay separate: light land, heavy land, physics fall (FL_LandV), trip / stumble (CT_*). A pack landing clip never replaces
  the physics fall; test drops for at least 10 s (get-up takes ~7 s).

## 9. Visual contact audit and chain root contract (2026-12-01, visual pass)
- LOOK, then measure. A hold pose is accepted only after `vis_zone.txt` shots of ONE paused frame (visible body side / back / quarter, the driver
  mannequin from the same cameras, both hands close) AND the signed distances in `anat/vis/<label>.json` (bones: hand 3-5 cm, fingers 0-2 cm, ball 3-8 cm
  from the surface; a negative value is inside the prop). If the DRIVER shot is already wrong, the prop or the clip chain is wrong - not the body.
- CHAIN ROOT CONTRACT (replaces large runtime join shifts): every clip of a root-motion chain has its root under the pelvis (`chain_norm.py`).
  New zone clip -> add it to the zone spec, run `zone_clips.txt`, `chain_norm_run.txt`, `zone_resample.txt`, `zone_data.py`, `m_z05_mcp.py --data`.
  A join fix over ~15 cm after that is a real pose difference: find the entry frame (`join_fit.py`) or do not chain the two clips.
- PROPS FOLLOW CONTACT BONES of the driver in the hold pose, not root travel: surface = finger / toe line. Pack clips grip lips BELOW the walk surface
  (PAS2 braced hang 13 cm, UT ledge hang 31.5 cm): build the lip, do not move the character.
- TICK ORDER: an actor that moves the pawn's capsule for an animation must tick after the pawn and before the pawn's mesh; otherwise the pawn reads
  bone sockets as old pose + new capsule.
- Hand pin = position AND world rotation of the driver hand (PalmL / PalmR), per hand, only while the hand is planted or raised (`m_p07_mcp.py`).
- Finger poses come from the MetaHuman Hand Pack through `hp_make.txt`; the grip is applied only while a hand is planted (zone `Grip`).
- Self-overlap: `a_self.py <label>` (limb capsules, driver vs visible). Overlap that exists only on the visible body is a proportion / pin problem.

## 10. Contact layer and zone sweep (2026-12-01, open-items pass)
- A WORLD-SPACE IK target written by the pawn is one pose frame old. Use it only for a contact that is (nearly) still (planted hand: < 60 cm/s).
  Anything that must follow a moving limb is solved in the limb's own frame inside the AnimGraph (foot solver: KneeF* / KneeO* / KneeA*).
- An actor that moves the capsule after the pawn tick must add that motion to the pawn's world targets (zone v11: pawn `TZ_Loc`).
- Correction layers that assume an upright trunk (lean limiter, posture servo) are OFF while a zone montage plays (x (1 - TZ_W)). New layer -> check a
  cartwheel / roll clip: visible-to-driver hand distance must stay near the proportion offset (10-14 cm), not 30+.
- Visible body is larger than the driver (thigh +5.4 cm): knees are kept out of geometry by turning them sideways (knee guard), never by moving the
  foot or the pelvis. Toes reach a flat wall only on zones with `FootWall`; hands snap to rungs only on zones with a rung lattice (`SnapZ` / `SnapP`).
- SWEEP before acceptance of a zone set: `sweep.sh TAG B0 B1` (all zones), `a_sweep.py TAG`. A zone is clean when no DRIVER bone is more than 6 cm
  inside a prop; a penetration that the driver has too is a PROP / clip mismatch, one that only the visible body has is a proportion problem.
- Prop fit: `prop_fit.py TAG` -> `prop_apply.txt` on the lab level -> battery (`lab_test2.txt`). A fit that changes where or how a zone ENDS is wrong
  (the carved face was the support): `prop_revert.py`. Run `prop_apply.txt` again after `lab_refit.py`.

## 11. Contact plan (2026-12-01, foundation pass) — REPLACES the pawn contact layer of section 10
Section 10's knee guard, toe-to-wall push, rung snap, hand / thigh push and the pawn-written world hand pin are RETIRED (`m_p17_mcp.py`). They were
symptom layers on top of the real defect, proven in isolation (`Tools/Foundation_20261201/iso_make.txt`, `iso_sum.py`: all 124 zone clips retargeted
with no pawn and no layer of ours): the retargeter pins both feet to the driver's feet in EVERY frame, and the visible body is larger than the driver
(leg +6.1 cm, trunk +2.9, arm +2.4, shoulders -9.5). Knee error against the source from the retarget alone: p95 33 deg on free feet, max 96.
- The chain for a zone clip is now: driver clip -> retarget (unchanged asset) -> **contact plan** applied in ABP_Sph_Body_GASP -> visible body.
- The plan is DATA on the clip: 11 float curves (`CtPelX/Y/Z` body shift in component space, `CtFLX/Y/Z`, `CtFRX/Y/Z` foot correction in foot bone
  space, `CtAL`, `CtAR` hand contact weight). No curve = zero = locomotion untouched. Author: `contact_solve.py` (offline) -> `ct_bake.txt`.
- Rule of the solve: a limb that is NOT in contact keeps the source joint angles (FK); a limb in contact goes to the driver's contact point; the body
  is shifted by the weighted mean of what its SUPPORT contacts ask for (hands 2, feet 0.5), then toward any support the limb cannot reach.
  A short hand touch only places the hand; one the arm cannot reach is dropped. Feet on a wall / pole are free along the surface (WALLF families).
- Contacts cannot be told from a resting free limb by kinematics: climbing families are named in `contact_solve.py` (FOUR, HANDS, WALLF) and single
  clips are corrected in `contact_overrides.json`. A new climbing / hanging clip MUST be checked against these lists.
- Hands are CLOSED LOOP (target = the driver's hand bone read this frame in the AnimBP event graph). A pre-computed offset misses the hold by 2-4 cm
  because live layers (breathing) move the arm. Anything new that must hold a point uses the same pattern, never a pawn-written world target.
- Intake of a new clip: iso sample (src + fk) -> `contact_solve.py <clip>` -> read its line (contacts found, predicted knee / elbow error, body shift
  speed) -> `ct_bake.txt` -> `sheet_zone.txt` (visible rows against driver rows) -> `a_ct.py` (contact offset, extra slide, joint angles).
- Measures that mean something: joint angle against the DRIVER (pose fidelity), contact offset and extra slide at full plan weight (contact),
  signed distance to props for the VISIBLE body (environment). Visible-to-driver distance alone is not a pass criterion.
- Lab props: still stage blocks from root travel for most chain zones; the plan's contact points (`plan/<clip>.json` plants) are the basis for
  rebuilding them. A zone whose DRIVER passes through its prop cannot be accepted whatever the body solve does.
- Bulk curve writes: 5 clips per editor call (one call over 124 clips crashed the DDC HTTP client). Saves: `save_all.py clips|abp|pawn` (gated).

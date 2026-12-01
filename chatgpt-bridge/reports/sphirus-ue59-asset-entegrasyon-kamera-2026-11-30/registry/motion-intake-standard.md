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

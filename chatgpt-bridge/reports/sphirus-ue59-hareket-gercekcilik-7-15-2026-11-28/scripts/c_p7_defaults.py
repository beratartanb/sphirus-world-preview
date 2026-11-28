# c_p7_defaults.py (control, in memory; re-appliable): pass-7 player values on top of pass 6. builtins.P7P overrides entries.
import unreal as u, builtins
exec(open(u.Paths.project_dir() + 'Tools/UE59_20261126/c_p6_defaults.py', encoding='utf8').read())
P7 = {# arms: relaxed abduction target so the elbows clear the waist (measured elbow 13-15 cm from the torso midline, natural ~17-18)
      'PS_AbdBase': 7.5, 'CA_Tgt': 3.0, 'PS_DAMin': -24.0, 'IDL_Hold': 1.0, 'PS_AKIn': 20.0, 'PS_AKOut': 6.0,   # 11 -> 8 after the shoulder frame change (user: kollar açık). Idle look-around montages opened the arms to ~30 deg because the ABP fades all arm posture terms by ArmW (0 in any montage): ABP terms now use max(ArmW, ArmKeep), ArmKeep -> 1 at AKIn while the idle gate is open (w_armkeep7 + m_armkeep7); IDL_Hold = gate latch after the montage flag clears (m_idlehold7). Earlier: middle between 10 deg / no forearm flare and 12 deg: arm hangs straight, armpit gap, no glued upper arm
      # forearm counter-rotation (VI_Fore = KV / KR x arm adduction; tuned for the old IK arms) mostly off: hand 5.5 cm outside the elbow (was 9)
      'PS_KV': 0.12, 'PS_KR': 0.3,
      # hit reaction with muscle tone (m_imp7: joint-space motors): stronger / damped motors, less physics share, shorter recovery
      'IMP_OS': 1500.0, 'IMP_AVS': 150.0, 'IMP_W0': 0.55, 'IMP_Dur': 0.35,
      # traversal assist (m_ta7): scan range / edge heights above the feet / jump reach, air steering, wider catch + 0.15 s pull-in
      'TA_On': 1.0, 'TA_Range': 380.0, 'TA_HMin': 60.0, 'TA_HMax': 240.0, 'TA_JumpReach': 300.0, 'TA_SteerV': 380.0, 'TA_SteerK': 6.0,
      'LG_SnapA': 90.0, 'LG_PullT': 0.15,
      # upright spine like the reference (user: omurga referanstan daha kambur): segment-lean targets (pelvis>spine_03, spine_03>spine_05,
      # spine_05>neck_01, neck_01>head); measured idle before: +5.6 / -8.7 / -2.0 / +12.8 deg (forward head, mid-back break)
      'PS_B1': 3.0, 'PS_B2': -3.0, 'PS_B3': -3.0, 'PS_B4': 4.0,
      # lumbar integrator upper clamp (m_c3max7; was a literal 15): the female Core Motion idle leans ~30 deg in the lumbar segment
      'PS_C3Max': 15.0,
      # shoulders higher / further back in the thorax frame (squarer, open chest; user: omuz genişliği ve hacmi yetersiz)
      # 8 -> 6.5 (user: omuz üstleri yukarı kalkık / erkeksi): clavicles level instead of +3..5 deg, neck 1 cm longer; 5 droops (-6.6 deg)
      'PS_ShL': 4.0, 'PS_ShF': -2.4,
      # idle arm sway (m_armsway7): small breathing-rhythm abduction sway at rest
      'PS_SwayA': 1.2, 'PS_SwayF': 0.22,
      # idle-only narrower stance (m_stance7): feet 5 cm each toward the midline while standing still, in ~1 s, out in ~0.15 s
      # female Core Motion idle (c_cmidle7) already stands narrow (ankles 22.6 cm): only 2 cm per foot left; arms 9 deg + 3 cm hip clearance
      # (user: kollar yakın - the weight shift brings the hip to the hand; a9c3 A/B: min clearance 1.4 -> 2.1 cm)
      # ST_F (m_stancef7): idle feet 7 cm forward = body stacked over the ankles (female CM idle: pelvis 6.8 / chest 11.9 / head 12.9 cm ahead; 9 cm -> -5.2 / 0 / 1)
      # ST_Lean (m_lean7, 2026-11-27 user 'neden bu kadar öne eğik'): idle pelvis-layer sagittal roll -6 deg x ST_W; trunk 6.5 -> 0.9 deg, ST_F 7 -> 2.5 (column pelvis 3.8 / chest 5.1 / head 5.0 cm ahead of the ankles)
      # finger pose layer (w_handlbb7 + m_hands7: EnviroSense relaxed-open / grip poses retargeted to MH): open at rest and walk, loose fist running
      'HO_V0': 300.0, 'HO_V1': 450.0, 'HO_Run': 0.3, 'HG_V0': 350.0, 'HG_V1': 500.0, 'HG_Max': 0.8,
      # feminine locomotion layer (w_pelvis7 + m_femmo7): gait-phase hip drop / pelvis yaw / lateral shift toward the stance leg, foot IK on the
      # driver footprints with a 2.5 cm narrower foot line; x0.45 at sprint. fm A/B: roll-phase corr -0.38 -> -0.85, walk min ankle gap 10.5 -> 6.5
      'FM_Drop': 5.0, 'FM_Yaw': 4.0, 'FM_Shift': 2.0, 'FM_ZN': 10.0, 'FM_FN': 30.0, 'FM_RunK': 0.45, 'FM_IK': 1.0, 'FM_Nar': 2.5,
      # m_femmo7b: phase normalisers x2.5 / x2 at run speed + easing 10/s (run pelvis jerk p99 2.05 -> 1.73, sprint 2.42 -> 1.69)
      'FM_RunZ': 2.5, 'FM_RunF': 2.0, 'FM_SS': 10.0,
      # run / sprint arm carriage closer to the body (elbows were 21-23 cm out, max 31-34; abduction 22 / 24 deg): AbdRun 13.5 -> 6, AbdSpr 4 -> 2
      'PS_AbdRun': 6.0, 'PS_AbdSpr': 2.0,
      'ST_D': 2.0, 'ST_F': 2.5, 'ST_Lean': -6.0, 'ST_In': 1.5, 'ST_Out': 8.0,
      # idle elbow (m_elbow8, 2026-11-27 user 'kol açıklığı ve elleri'): VI_Fore + (EL_R, EL_P, EL_Y) x ST_W; EL_Y = flexion (5.8 -> ~15 deg at 10); PS_AbdBase 9 -> 7.5
      'EL_R': 0.0, 'EL_P': 0.0, 'EL_Y': 10.0,
      # 2026-11-27 night (user: walking hands pass through the legs, feminine walk / run, stiff straight neck in the run):
      # m_elbow9 forearm carry ELW_P x FM_W (walk hand-hip clearance min 0.6 -> 3.3 cm, p5 1.4 -> 5.2); arm-thigh clearance radius / target
      # updated to the fuller B60+ hips (CA_Rad0 9.3 -> 10.5, CA_Tgt 3 -> 5); run hips FM_RunK 0.45 -> 0.6;
      # run neck follows the trunk lean (PS_R4 0.3 -> 0.85, PS_HMove 2 -> 6; neck-chest pitch 6.9 -> ~20 deg); m_neckrun9 NK_/HD_ terms 0.
      # p39 check: CA_Rad0 10.5 / CA_Tgt 5 opened the RUN arms 17.7/14.5 -> 21.4/17.6 deg -> back to 9.3 / 3; walk clearance from ELW_P alone (8)
      'ELW_P': 8.0, 'ELW_Y': 0.0, 'CA_Rad0': 9.3, 'CA_Tgt': 3.0, 'FM_RunK': 0.6, 'PS_R4': 0.85, 'PS_HMove': 6.0,
      'NK_X': 0.0, 'NK_Y': 0.0, 'NK_Z': 0.0, 'HD_X': 0.0, 'HD_Y': 0.0, 'HD_Z': 0.0,
      # 2026-11-27 late (user: hands still enter the hips in walk / jog / run): posed-mesh snapshots (hk_skin12, ref13/skinsum.py) - hand in the
      # hip / bodysuit in 27-33 % walk, 17-36 % jog, 16-18 % sprint, 82-100 % idle frames (1.7-2.2 cm) while CA_CL read 0.4-7 cm, and CA_L only
      # reached the arm through the ~1 s abduction servo. m_catw13: CA_L/R x CA_TW -> humeral EXTERNAL rotation (VI_Arm Z, fast; elbow stays
      # close), m_cafast13: CA_FF x CA_L on the forearm carry; servo retuned (target 11.5, K 2, max 16, rise 200, fall 15), ELW_P 11, EL_P 3.
      # Result s13_mG / s13_iG: walk 0/0 %, jog 6/6 %, sprint 3/8 %, idle 0/0-4 %; hand jerk unchanged; elbow lateral +0.6-1.3 cm.
      'CA_Tgt': 11.5, 'CA_K': 2.0, 'CA_Max': 16.0, 'CA_Rise': 200.0, 'CA_Fall': 15.0, 'CA_FF': 0.5, 'CA_TW': 2.5, 'ELW_P': 11.0, 'EL_P': 3.0,
      'AT_X': 0.0, 'AT_Z': 0.0, 'ATR_X': 0.0, 'ATR_Z': 0.0,
      # 2026-11-28: the fast paths doubled hand jerk (walk p99 2.5 -> 5.0) -> m_casmooth13 exponential follower CA_SL/R (CA_SK 6 /s) with
      # CA_TW 3.5 / CA_Fall 8 (s13_sA: walk 3/3 %, jog 11/6 %, sprint 8/3 %, idle 4/7 % in-body; hand jerk walk 2.7, jog 6.2 vs 2.5 / 5.0 before).
      'CA_SK': 6.0, 'CA_TW': 3.5, 'CA_Fall': 8.0,
      # m_rotrate13 / 13b: finite ground yaw rate after the GASP PreCMCTick (which writes -1 = instant). The visible MetaHuman copies the
      # driver pose one frame late, so a 1-frame 90 deg capsule snap showed as a body pop (key turns: head acc 12.2 -> 4.7, feet 18.7 -> 13.1;
      # same MM clips, same path). 0 = GASP default.
      'GR_RotRate': 900.0,
      # m_jumpmont13: AM_Sph_Jump (Core Motion am_Jump, arms overhead: hands +74..76 cm over the pelvis in flight, +56..60 at touchdown) off;
      # the GASP jump / fall / land clips drive the jump (stand +38 / touchdown +33, walk +26 / +26). 1 = old montage.
      'GR_JumpMont': 0.0,
      # m_ledgehands13(b) + c_ledgeik13 (visible ABP hand TwoBoneIK): during a GASP traversal hang the MetaHuman hands sat 10-25 cm above the
      # ledge and 5-15 cm in front of the wall (FK arms, other proportions) -> hands IK'd onto the traced edge (wrist LH_Up over the top,
      # LH_In over the edge, weight within 8..8+LH_R cm, eased LH_K /s, released when the pelvis is LH_Rel over the top). Edge error 11.6 -> 2.2 cm.
      'LH_K': 10.0, 'LH_In': 5.0, 'LH_Up': 6.0, 'LH_R': 35.0, 'LH_Rel': 15.0,
      # 2026-11-28 user frames (hands still in the air at the reach and the push-over): m_ledgehands13c-f - effector = DRIVER hand + LH_Up
      # (motion-warped onto the ledge), weight from the driver palm's distance to the top surface, hand IK keeps the hand rotation
      # (c_ledgeik13b), release only by distance (LH_Rel 80): visible palm on the surface -4..+4 cm (was +7..+12), air hand-frames 50 -> 15.
      'LH_K': 14.0, 'LH_Up': 3.0, 'LH_Rel': 80.0,
      # m_twff13 (user: left / right arm swing inconsistent in walk / run): the reactive twist fired per stride differently (sprint L stride sd
      # 3.97 -> 5.72 cm, lateral range 8 -> 16 cm). Feed-forward external rotation by speed (TWF_W walk 12 / TWF_J jog-sprint 13 deg, eased
      # TWF_K 3 /s) + small reactive twist CA_TW 1.0: sprint L sd 4.15, walk 3/0 %, jog 11/3 %, sprint 11/5 % in-body, sprint arm abd L/R 13/22.
      'TWF_W': 12.0, 'TWF_J': 13.0, 'TWF_K': 3.0, 'CA_TW': 1.0,
      # m_braced13 / m_bracefeet13 / m_bracedguard13 / m_bracedhands13 / m_bracedend13 (user: climbing should show effort, a foot braced on the
      # wall pushing up): jumps at 160-260 cm walls within BR_DMax cm -> AAMS StandToBracedIdle + LG pull to the hang point (BR_Dur s) -> braced
      # hang (feet IK'd onto the wall face BF_Off cm, hands pinned on the ledge top + LH_Cap) -> LG_HoldUp s effort -> Braced_Mantle at BR_Rate
      # (feet keep pushing the wall for BF_MT s). Flying guard while hanging. 170 / 210 / 250 cm walls: palms +3..+13 over the top, ankles 15.6 cm off the wall.
      'BR_On': 1.0, 'BR_DMax': 120.0, 'BR_Dur': 0.8, 'LG_HoldUp': 0.45, 'BR_Rate': 0.85, 'BF_Off': 12.0, 'BF_MT': 0.7, 'BF_K': 8.0,
      'LH_Cap': 6.0, 'LH_W0': 20.0, 'LH_W1': 32.0,
      # user: "iki kolu ile böyle kendini kaldıramaz ... bir bacağını üst yüzeye yatırıp ... çapraz olarak yukarı": m_mclimb13 leg-over climb
      # (SphL_AS_Vault_MantleClimb, w_ledge_rtg13) replaces the braced route (BR_On 0, kept as an option); w_ikfoot13 baked ik_foot tracks into
      # every SphL clip (GASP LegIK had pinned both feet side by side through all ledge montages). Clip ledge: face 78 cm / top 196 cm.
      'MC_On': 1.0, 'MC_Rate': 0.92, 'MC_Face': 78.0, 'MC_Top': 196.0, 'BR_On': 0.0,
      # 2026-11-28 extra grounded moves (user: "gerçekçilik katacak ekstra hareketler"): m_hang13 shimmy (SH_On2) + leg-hook climb from the hang
      # (HC_*: FreeHang_Mantle, free-hang start HC_Down lower / HC_Fwd closer), m_hangrot13 (no capsule turning while hanging / climbing),
      # m_dropstep13 drop into a hang from an edge with Crouch (DH_*: turn in place DH_TurnT s, then StandDropToIdle) and knee-high step-up (MS_*).
      'SH_On2': 1.0, 'HC_On': 1.0, 'HC_Fwd': 38.0, 'HC_Down': 63.0, 'HC_W': 0.2, 'HC_Rate': 0.95,
      'DH_On': 1.0, 'DH_Fwd': 90.0, 'DH_TurnT': 0.8, 'MS_On': 1.0, 'MS_Face': 55.0, 'MS_Top': 47.0,
      # m_dropfix13 + hang height: with the ik_foot-fixed SphL clips the braced hang palms sat 15-25 cm over the top at LG_HandUp 52 -> 66
      # (palms +8..+15). Drop -> shimmy x2 -> leg-hook climb verified end to end (v44_drop3).
      'LG_HandUp': 66.0,
      # m_runswing13 (user: run arms "çok kısa bir tekrarda ... aynı yere savruluyor", left arm still slightly off): the jog hand arc sat in
      # front of the body (+34..-8 cm); swing layer on the upper-arm flexion (bias back AS_Bias, clip swing phase amplified AS_K, per-side
      # incommensurate variation AS_N) -> jog +33..-17, sprint +43..-29 cm; reactive clearance x CA_RunK at run speed, TWF_J 13 -> 16.
      'AS_Bias': 10.0, 'AS_K': 0.45, 'AS_N': 0.2, 'CA_RunK': 0.75, 'TWF_J': 16.0,
      # m_armfix14 / 14b (user: run elbows lift too far back, arms open too wide, left arm wanders, sprint stop flails): no back bias (sprint
      # elbow-up p95 +6.5 -> -2.3 cm), mild amplification, stop damping AS_KS on the clip swing, clearance servo x0.4 at run (sprint abd p50 L
      # 28.5 -> 22), reactive twist 0.3, left abduction trim ATY_LK -6 (moving-speed weighted).
      'AS_Bias': 0.0, 'AS_K': 0.15, 'AS_N': 0.15, 'AS_KS': 2.0, 'CA_RunK': 0.4, 'CA_TW': 0.3, 'ATY_LK': -6.0, 'ATY_RK': 0.0,
      # m_travtry14 (user: wall climb hard to trigger, no foot-step run climb): window by speed 0..450 -> 130..330 cm (was 0..300 -> 110..260),
      # jump buffer 0.7 s when running at a reachable wall beyond the window, standing leg-over only below 150 cm/s, faster leg-over.
      'TR_DA': 130.0, 'TR_DB': 330.0, 'TR_SpB': 450.0, 'TR_HMax': 270.0, 'TR_Look': 520.0, 'TR_PendT': 0.7, 'TR_PendSp': 150.0,
      'MC_MaxSp': 150.0, 'MC_Rate': 1.05,
      # m_travtry14b: buffer only if the wall enters the window within TR_PendT; walking (<= ~200 cm/s) keeps the leg-over climb.
      'TR_PendT': 0.6, 'MC_MaxSp': 220.0,
      # m_freehang15 (user photos: hands floating, feet crossed, knees in the wall while hanging): free hang clips, capsule offsets for the
      # free-hang pose (hands 199 cm over the root, under the body), hand IK onto the top in every hang, leg-hook climb offset ~0.
      'LG_HandUp': 113.0, 'LG_HandBack': 17.0, 'HC_Fwd': 0.0, 'HC_Down': 0.0, 'LH_HangIn': 4.0, 'LH_HangZ': 3.0, 'LG_HangIK': 1.0,
      # m_hangsettle15: hang idle capsule eases to LG_C (normal + height) at 4 /s.
      'LG_SetK': 4.0, 'HC_Fwd': 40.0, 'HC_Down': 12.0,
      # m_landcap15 (user photo: waist ~90 deg after a jump landing; GASP Land_Run/Sprint_Light clips pitch the trunk 75-76 deg): driver
      # trunk pitch over LD_Cap counter-rotated on the visible spine_03/05 (sprint landing visible peak 40 -> ~33, mid-land 25 -> 11).
      'LD_Cap': 28.0, 'LD_S': -2.0, 'LD_Frac': 1.0,
      # 2026-11-28 arm/posture round (user: arms feel like jelly, palms forward / floating, forearms out, sprint left arm harsher, odd neck
      # after a walk stop, shoulders slump too much when tired). Measured visible vs driver jerk: the run swing layer (AS amplification + stop
      # damping) made the stops 1.6-1.9x jerkier -> off (stop jerk ~1.1-1.25x, sprint L/R hand speed balanced 462/467); forearm out walk
      # 23 -> 12 deg (driver 8) with ELW_P 4 / EL_P 1; forearm roll PR_L/PR_R (m_palmroll15): palms 13-24 deg forward -> ~10 deg backward of
      # medial (driver 14-32); trunk biases PS_B2/B3/B4: idle trunk -6 -> -1 deg (sway-back gone), after-stop -4 -> -2; fatigue shoulder /
      # breathing amplitude about -40 %.
      'AS_K': 0.0, 'AS_N': 0.0, 'AS_KS': 0.0, 'ELW_P': 4.0, 'EL_P': 1.0, 'PR_L': 25.0, 'PR_R': 32.0, 'PS_B2': 1.0, 'PS_B3': 2.0, 'PS_B4': 2.0,
      'PS_ShEffL': 0.25, 'PS_ShEffF': 0.3, 'PS_BrEff': 1.5, 'BR_FatK': 0.7,
      # user: stopping from a run still too quick -> release coast decel CS_Dec 520 -> 340, gait-down boost CS_K 1 -> 0.3 (sprint stop
      # 1.09 s / 342 cm -> 1.39 s / 476 cm, jog 0.65 -> 0.92 s); gait-up acceleration in c_acm15 (AC_Sph_Motion.GaitUpAcc 0.30).
      'CS_Dec': 340.0, 'CS_K': 0.3,
      # m_travstart15 (user: vaulting is abrupt and the body goes through objects): traversal montages start at the time matching the ledge
      # distance (hurdle / mantle / climb run-in starts 441 / 389 / 391 cm before the ledge); t = 0 from 166 cm carried the capsule through
      # the box at floor height then snapped back 150 cm. 70-125 cm hurdles: back-snap 0, visible penetration 0 (was pelvis 13 / legs 19 cm).
      # m_hurdlelift15 visual lift kept off (HU_K 0). Wider window (TR_DB 380) and longer jump buffer (0.9 s) now that the start matches.
      'TR_StK': 1.0, 'HU_K': 0.0, 'HU_H0': 45.0, 'HU_Pre': 70.0, 'HU_Post': 80.0, 'HU_Fade': 40.0, 'TR_DB': 380.0, 'TR_Look': 600.0, 'TR_PendT': 0.9}
P7.update(getattr(builtins, 'P7P', None) or {})
c = u.get_default_object(u.load_asset('/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player').generated_class())
for k, v in P7.items(): c.set_editor_property(k, v)
print('P7DEF', {k: c.get_editor_property(k) for k in P7})

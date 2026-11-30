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
      'TR_StK': 1.0, 'HU_K': 0.0, 'HU_H0': 45.0, 'HU_Pre': 70.0, 'HU_Post': 80.0, 'HU_Fade': 40.0, 'TR_DB': 380.0, 'TR_Look': 600.0, 'TR_PendT': 0.9,
      # m_armsettle16 (round 16, user: climb / drop arms in odd places, 'kırılıyor gibi'): visible vs driver hand after a climb 30-53 cm,
      # after a 3 m landing 43-63 cm, hang gap 94 cm. Arm posture servo rate-limited (PS_RateMax deg/s, x0.2 -> 1 over PS_SetT after any
      # air / montage / ledge transition, eased to 0 in the air); clearance servo eased to 0 in transitions (CA_GK /s); hang hand IK only
      # while the driver palm is within LH_HW0..LH_HW1 cm below the ledge. Sprint carriage SR_* defaults off until tested.
      'PS_RateMax': 45.0, 'PS_SetT': 0.5, 'CA_GK': 8.0, 'LH_HW0': 20.0, 'LH_HW1': 50.0, 'SR_V0': 300.0, 'SR_V1': 560.0, 'SR_EF': 0.0,
      'SR_Lean': 0.0, 'SR_AK': 0.0,
      # m_landfix16: the round-15 landing cap fired after climbs (no landing) and over-corrected 2x (trunk thrown backward over the squat,
      # neck 12 cm behind the pelvis). Now only within LD_Win s after OnLanded, allowed pitch + squat depth (LD_SqK), total 0.7 x excess.
      'LD_T': 10.0, 'LD_Win': 1.2, 'LD_SqK': 30.0, 'LD_S': -0.7,
      # m_backswing16: run hand-in-body = back-swing into the buttock; phase-locked back-swing abduction BS_* (tuned below if tested).
      'BS_K': 0.0, 'BS_F0': 5.0, 'BS_F1': 15.0, 'BS_W0': 200.0, 'BS_W1': 350.0, 'BS_SL': 1.0, 'BS_SR': -1.0,
      # round 16 final: run arm carriage. Back-swing abduction measured on the VISIBLE hand (m_backswing16b; the posture clavicle
      # retraction puts the visible hand ~16 cm behind the hip while the driver hand stays at the pelvis), same sign both sides (posture
      # convention), moderate 12 deg (user earlier: arms too open). Run-only forearm carry / twist (FM_RunK x ELW_P only above walk speed).
      # Sprint carriage from jog speed: elbow flexion 12, trunk lean 8 (SR_W 250..450 cm/s), swing gain off (SR_AK 0.3 made the left worse).
      'BS_K': 12.0, 'BS_F0': -8.0, 'BS_F1': 12.0, 'BS_SR': 1.0, 'FM_RunK': 2.0, 'CA_TW': 1.0, 'CA_RunK': 0.75,
      'SR_V0': 250.0, 'SR_V1': 450.0, 'SR_EF': 12.0, 'SR_Lean': 8.0, 'SR_AK': 0.0,
      # m_landstum16 (user: falling -> trunk should go forward with one or two stagger steps, not be pulled upright): landing faster than
      # LS_V with forward speed > LS_Sp0 plays GASP Land_Stumble L/R (landing foot) from touchdown LS_Start, rate speed/LS_ClipV, stopped
      # after LS_Dur clip-s (lean peak + ~2 catch steps); the trunk cap is off for that landing. 3 m drops: trunk 46-52 deg forward.
      'LS_V': 600.0, 'LS_Sp0': 120.0, 'LS_ClipV': 430.0, 'LS_RMin': 0.7, 'LS_RMax': 1.25, 'LS_Start': 1.0, 'LS_Dur': 0.9, 'LS_BIn': 0.08,
      'LS_BOut': 0.35,
      # m_vismooth16 / 16b (user: walk/jog/sprint shake, arm/skeleton jumps in falls and sudden moves): every visible-body correction
      # (VI_* vectors, PPelvis / PPelvisT) through a VInterpTo / RInterpTo follower at VS_K 15/s. Visible/driver high-frequency shake:
      # walk hands 0.32 -> 0.26 (driver 0.24), jog head 0.50 -> 0.41 (0.41), sprint head 0.57 -> 0.42 (0.32), pelvis 0.40 -> 0.34 (0.33).
      'VS_K': 15.0,
      # m_turnbrake17 (round 17, brief: turn speed loss tied to speed and angle): 90 deg key turns lost 27/19/9-13 % walk/jog/sprint
      # (inverted: GASP sprint ground friction 5 -> 3); turn brake on the velocity for 20-80 deg (fade 120-150, reversals untouched)
      # -> 45 deg 1/5/8 %, 90 deg 27/31/33 %; planted-foot slide unchanged.
      'TB_K': 4.5, 'TB_A0': 20.0, 'TB_A1': 80.0, 'TB_V0': 250.0, 'TB_V1': 580.0,
      # round 18 run-arm carriage (m_runarm18/18b, A/B r18_arm0..8): arc re-centred forward, far back-swing compressed, elbow opened on
      # the back-swing, posture clearance target raised (hand-thigh gap jog 11.7/14.1 -> 16.2/18.3 cm, sprint hand-behind height 23 -> 18 cm).
      'RA_B0': 8.0, 'RA_B1': 12.0, 'RA_L0': 11.0, 'RA_L1': 19.0, 'RA_V0': 230.0, 'RA_V1': 380.0, 'RA_S': 10.0, 'RA_Sh': 12.0, 'RA_K': 18.0,
      'RA_AY': 14.0, 'RA_KE': 10.0, 'SR_EF': 4.0, 'CA_Tgt': 16.0, 'CA_Max': 20.0,
      # round 18 environment touch (m_touch18/18b/18c, test r18_touch3): palm press < 50 cm, fingertip 50-72 cm, walk or slower.
      'EN_On': 1.0, 'EN_Reach': 72.0, 'EN_Palm': 50.0, 'EN_PO': 4.0, 'EN_TO': 14.0, 'EN_Z': 22.0, 'EN_SW': 16.0, 'EN_FwdK': 0.55,
      'EN_V0': 160.0, 'EN_V1': 230.0, 'EN_A': 0.9, 'EN_K': 5.0, 'EN_TipPalm': 0.35,
      # round 19 (2026-11-29, user: elbow flip on wall touch, walk arms too open, jog/sprint sway, stop arm snap, landing waist break,
      # wall run-up, close-range jump, contact collapse, always-on grab). Touch reach window (m_touch18d, r18_touch4): no touch when the
      # wrist target is closer than EN_RMin to the shoulder or behind it; walking = fingertip; reach 72 -> 58 (62 cm hand floated).
      'EN_RMin': 44.0, 'EN_Back': -0.3, 'EN_TO': 17.0, 'EN_Reach': 58.0,
      # user photo (wrist bent back on the hip-height palm press): m_r19e finger axis = forearm line on the wall; palm press only very close.
      'EN_Palm': 38.0, 'EN_TipPalm': 0.6,
      # arms / sway (A/B r18_mixA-B, r18_stopA-B): walk hand lateral 27.6/26.0 -> 25.3/22.8 cm, trunk roll jog 1.76 -> 1.38, sprint
      # 1.56 -> 0.87 cm; CA_Tgt 12 raised jog hip-in to 5-7 %, so 14.
      'CA_Tgt': 14.0, 'PS_AbdBase': 6.0, 'FM_Shift': 2.6, 'FM_Drop': 6.0, 'FM_Nar': 3.2, 'FM_RunK': 1.0, 'FM_RunZ': 1.5,
      'PS_RateMax': 30.0, 'PS_SetT': 0.7,
      # stop arm transient cap (m_r19 A): stop clips flare the upper arm to 48-57 deg in one step.
      'PS_XK': 2.0, 'PS_XCap0': 28.0, 'PS_XCap1': 46.0, 'PS_XS': 25.0,
      # the A-pose after stops and the open walking arms were the hip-clearance servo at FULL gain below 250 cm/s (idle hands rest by
      # the thigh -> (CA_Tgt - clearance) x 2 = 15-20 deg out, slow 8 deg/s release). Low-speed gain 2 -> 0.6, run end CA_RunK 3 keeps
      # jog/sprint gain (~1.6 at 415); faster release. r19_mixF/stopF: walk lateral 26.0/24.4 -> 20.1/18.8 cm, stop 31.7 -> 22.9 cm.
      'CA_K': 0.6, 'CA_RunK': 3.0, 'CA_Fall': 20.0,
      # landing: normal jump landings fall 450-550 cm/s (under LS_V 600, no stumble) and the LD cap pushed the trunk back.
      'LD_S': 0.0, 'LS_V': 450.0,
      # close-range standing traversal (m_r19 B; MantleStep 30-80, MantleJumpUp_1m 80-140, MantleClimb 140-270)
      'JU_On': 1.0, 'JU_DMax': 60.0, 'JU_MaxSp': 200.0, 'JU_HMin': 80.0, 'JU_HMax': 140.0, 'JU_Face': 14.0, 'JU_Top': 96.0,
      'JU_W0': 0.4, 'JU_W1': 1.1, 'JU_End': 1.6, 'MC_W0': 0.34, 'MC_W1': 0.67, 'MC_End': 2.2,
      # wall run-up (m_r19 C) and always-on grab (wider catch radius, assist for walls up to 360)
      'WR_On': 1.0, 'WR_N': 2.0, 'WR_Vz': 420.0, 'WR_VzMin': 120.0, 'WR_DMax': 75.0, 'WR_HMax': 400.0, 'WR_Push': 60.0,
      'LG_Snap': 55.0, 'TA_HMax': 360.0, 'LG_RoomOff': 12.0,
      # contact over (m_r19 D): stagger/down torso bumps try the traversal first
      'CT_OverOn': 1.0, 'CT_OverL': 2.0,
      # swimming (m_r19 E): water physics volume -> CMC swim; buoyancy 1.67 floats the capsule ~60 % immersed (centre 17 cm under the
      # surface); r19_swim bobbed out of the water (+-28 cm) -> buoyancy 1.25 (80 % immersed, centre 53 cm under the surface, pool
      # fluid friction 2.0); swim loop root = water surface (mesh raised 141), treading idle head 143 above root (mesh raised 16).
      'SW_On': 1.0, 'SW_V0': 50.0, 'SW_V1': 90.0, 'SW_Drop': -141.0, 'SW_DropI': -16.0, 'SW_Buoy': 1.25, 'SW_ZK': 3.0, 'SW_Rate': 0.75,
      # m_r19c: mesh root from the real water surface (pond 105-145 cm deep): swim root at the surface, treading root 125 below it.
      # in game the swim pose pitches feet-down (driver pelvis 23 cm above the root, r19_swim4): root 45 under the surface keeps the pelvis
      # ~17 cm under it; treading root 135 under -> head ~15 cm out (r19_swim5).
      # m_r19d: closed loop on the DRIVER PELVIS (pond bed contact changed the pose offset 23 -> 47 cm): pelvis depth under the surface.
      'SW_RootS': 17.0, 'SW_RootI': 42.0, 'SW_ZK': 1.5,
      # swimmer's hand: the relaxed overlay curls 35-47 deg, so the overlay is OFF while swimming (m_r19e switch kept) and the swim clips
      # carry straight reference fingers (w_swimhand19: constant 23-26 deg, symmetric, r19g_swimH).
      'SW_HandO': 0.0, 'SW_HandG': 0.0,
      # ---- round 20 (2026-11-30, m_r20_mcp.py; battery d20a_*): no kneel from bumps; Unarmed wall-hang set (catch / idle / shimmy 20 cm /
      # push_up, clip ledge = hang root + 218 -> HC_Down 20 with capsule 110 under the top); wall guards; touch window + front press;
      # landing smoothing (LD_S = weight of the low-passed trunk pitch) and tiers (stumble < 620 <= heavy < 820 <= roll, impact cm/s);
      # arm penetration term; stairs run 170 -> 300 cm/s (FootPlacement pelvis MaxOffset 20, pel20.py).
      'WG_K': 8.0, 'WG_Knee': 6.0, 'WG_Off': 6.0, 'WG_Max': 30.0, 'WR_Rate': 1.5,
      'LG_IdleT': 0.25, 'LG_HandUp': 110.0, 'HC_Fwd': 0.0, 'HC_Down': 20.0, 'HC_W': 0.6, 'HC_Rate': 1.0, 'SH_Step': 22.0, 'SH_Dur': 0.8,
      'EN_FZ': 30.0, 'EN_FReach': 64.0, 'EN_RMax': 56.0, 'EN_FK': 5.0, 'EN_Back': 0.1, 'EN_V0': 110.0, 'EN_V1': 160.0, 'EN_K': 3.5,
      'LD_SmK': 4.5, 'LD_S': 0.8, 'LD_Frac': 1.0, 'LD_Win': 1.4,
      'LS_VH': 620.0, 'LS_VR': 820.0, 'LS_DurS': 0.9, 'LS_DurH': 1.0, 'LS_DurR': 1.25,
      'CA_Pen': 8.0, 'CA_PenK': 3.0, 'CT_StairRunV': 300.0,
      # m_r20b: tiers re-set from OnLanded speeds (1.5 m drop 640, 2.5 m 810, 4 m 1010); front press reach; stand-off by speed;
      # climb ends at 1.9 clip s; stop glide.
      'LS_VH': 700.0, 'LS_VR': 900.0, 'LD_S': 1.0, 'EN_FReach': 72.0, 'CT_StandOffW': 2.0, 'HC_End': 1.9,
      'GL_On': 0.0, 'GL_Dur': 0.45, 'GL_V0': 330.0, 'GL_S0': 0.7, 'GL_S1': 0.35,
      # d20f/d20g: the glide changed nothing (stops are clip-bound: jog 0.93 s / 2.3 m, sprint 1.5 s / 5.3 m, half the speed is lost in the
      # last 0.25 s) -> GL off, open item. Front press needs the reach factor at 54 cm (EN_Reach 66) and a chest-height target.
      'EN_Reach': 66.0, 'EN_FZ': 36.0,
      # ---- round 21 (2026-11-30, m_r21_mcp.py; user play review with photos)
      'EN_DMin': 34.0, 'LS_NoIn': 0.5, 'SZ_On': 0.0, 'SZ_K': 12.0, 'SZ_Max': 30.0, 'FM_YawB': 0.0, 'MC_HMax': 215.0, 'GC_On': 0.0,
      'WR_VzMin': 300.0, 'WR_Vz': 380.0, 'LG_PullT': 0.3, 'LG_SnapA': 70.0, 'HC_Rate': 0.85, 'LG_HoldUp': 0.7,
      'CA_Rise': 70.0, 'CA_PenK': 2.0, 'LD_SmK': 3.0, 'LD_Win': 1.8, 'CT_StandOffW': -12.0,
      # m_r21b: palm axes (EN_PX/PY), physics trip fall, crouch arm offset; high drops = physics fall instead of the athletic roll
      # (LS_VR never, FL_LandV -900); EN_FZ 44 (palms at chest height)
      'EN_PX': 1.0, 'EN_PY': 1.0, 'FL_TripK': 220.0, 'LS_VR': 5000.0, 'FL_LandV': -900.0, 'EN_FZ': 44.0, 'CR_ArmX': 0.0, 'CR_K': 6.0,
      # measured (d20pa/pb_press, palm21.py): EN_PX -1 = fingers up, palm on the wall (+1 = fingers down); d20sz_stairjog: post-move step
      # smoothing halves the stair jitter (p95 11.7 -> 5.9), flat jog unchanged; d20yp_mix: FM_YawB +4 moved the hip line -4.3 deg ->
      # -3.5 centres the walk; CR_ArmX had no effect on the crouch hands (open).
      'EN_PX': -1.0, 'SZ_On': 1.0, 'FM_YawB': -3.5, 'EN_FZ': 48.0,
      # m_r21c: hang at least 0.9 s before the push-up; step smoothing only for pops over 6 cm
      'LG_ClimbMin': 0.9, 'SZ_Min': 6.0,
      # ---- round 22 (2026-11-30, m_r22_mcp.py): crouch hand IK, landing trunk follow rate, stairs stumble; coast-stop down to walk speed
      # (d20s0-s2_stops: CS_VEnd 320 -> the last 207 cm/s were lost in 0.25 s; 205 = run-to-walk transition then a walk stop);
      # walk style: hip drop / shift a little larger (WalkSpeeds set below).
      'CR_Back': 14.0, 'CR_Dn': 6.0, 'CR_In': 3.0, 'CR_HA': 0.7, 'LD_EK': 40.0, 'ST_On': 1.0, 'ST_V': 470.0, 'ST_Dur': 0.6,
      'CS_VEnd': 205.0, 'CS_Max': 1.3, 'FM_Drop': 7.5, 'FM_Shift': 3.2,
      # m_r22b: crouch hand pull only beyond CR_Keep ahead of the pelvis; crouch brake floor (ClipMin 100 standing); stairs stumble by
      # sprint request
      'CR_Keep': 6.0, 'CR_Back': 22.0, 'CR_ClipMin': 380.0, 'CR_ClipMin0': 100.0, 'ST_V': 280.0,
      # ---- round 23 (2026-11-30). Stride: Unarmed walk loop in the walk DB (w_uwalk23) + Motion Matching play-rate floor 1.0
      # (c_mmrate23.py); foot stride warping and the hand-position hip guard were tried and dropped (slide / elbow reversal).
      # m_r23d/e: forearm-waist clearance into the arm clearance CA_CL; ATY trim moved to the sprint band; arm abduction target 6 -> 9.
      'WC_On': 1.0, 'WC_Rad': 4.0, 'PS_AbdBase': 9.0,
      # m_r23f/h/i: foot IK target + capsule velocity x dt, swing-weighted (variable-dt run: visible foot acc 1.6-2.0x driver).
      'FT_VK': 1.0,
      # round 23b (user: hip sway shakes the body too much in walk and runs -> revert the trial): added hip drop / shift off; visible
      # pelvis sway back to the clip's own (d2023s0_mix walk 4.2 cm / 8.2 deg, jog 2.4 cm, sprint 3.1 cm; was 8.4 / 16.5, 6.0, 7.7).
      'FM_Drop': 0.0, 'FM_Shift': 0.0,
      # round 24 m_r24a: foot compensation speed band as variables (was literal 250..350).
      'FT_V0': 250.0, 'FT_V1': 350.0,
      # round 24: feminine foot IK (narrowing via world-space FootT targets) = the variable-frame-time foot jitter source (d2024xk_mix:
      # visible/driver foot accel walk 2.5x -> 1.05x, jog 2.2x -> 1.1x, sprint 2.1x -> 1.15x, spikes >4 cm 90 -> 3). Style layer off.
      'FM_IK': 0.0,
      # m_r24b: crouch hand target pushed out of the visible thigh segment (radius CR_R).
      'CR_R': 12.0,
      # c_palmorder24 + m_r24c: palm nodes after the hand IK, real visible-hand axes (finger X, palm Y), finger direction along the
      # forearm on the wall + EN_FUp up.
      'EN_PX': 1.0, 'EN_PY': 1.0, 'EN_FUp': 40.0,
      # m_r24d: crouch hand push in 3D; crouch hand-IK fade-out rate CR_KOut (stand-up clip sweeps the hands through the thighs).
      'CR_KOut': 2.0,
      # m_r24e: wall steps only with a run-up (recent peak speed TR_SpPk >= WR_VMin); standing wall steps were the 'climbs half the
      # wall by itself' report.
      'WR_VMin': 120.0,  # m_r24f also requires JumpCurrentCount > 0; TR_SpPk decays in the air, 120 = run-up passes, standing fails
      # m_r24g: side fingertip touch - fingers lean into the wall (EN_FIn), fingertip target closer (EN_TO 17 -> 10).
      'EN_FIn': 1.0, 'EN_TO': 7.0,
      # m_r25a: mesh wall guard also while airborne close to the traversal wall (approach flight legs 43-47 cm into the wall).
      'WG_FallD': 140.0, 'WR_VzMin': 400.0, 'WR_DMax': 115.0}  # wall step at foot contact (d2025zd_runwall3: legs in wall 46 -> 3 cm)  # d2024ub: tip gap 15.9 -> ~5 cm (knuckle + 8 cm estimate)
P7.update(getattr(builtins, 'P7P', None) or {})
c = u.get_default_object(u.load_asset('/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player').generated_class())
for k, v in P7.items(): c.set_editor_property(k, v)
# round 22: calmer walk with a shorter stride (GASP gait speeds forward / strafe / back; was 180 / 170 / 150)
c.set_editor_property('WalkSpeeds', u.Vector(*getattr(builtins, 'WALK22', (128.0, 124.0, 118.0))))
print('P7DEF', {k: c.get_editor_property(k) for k in P7})

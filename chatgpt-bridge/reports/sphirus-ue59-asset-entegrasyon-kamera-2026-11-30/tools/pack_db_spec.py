# pack_db_spec.py (2026-12-01): which new-pack clips replace which GASP Relaxed chooser databases (user: replace OUR jump/fall/land/crouch/slide).
# DB name -> (schema source DB, [clips], [Relaxed keys it replaces]). Clip names: T = UT copy SphT_*, P = Parkour copy SphP_*.
T = '/Game/Sphirus/Player/Anim/Traversal/UT/SphT_'; P = '/Game/Sphirus/Player/Anim/Parkour/SphP_'
R = '/Game/Characters/UEFN_Mannequin/Animations/MotionMatchingData/Databases/Relaxed/'
DBDIR = '/Game/Sphirus/Player/GASP/DB/Pack'
SPEC = {
 'PSD_Sph_X_Jumps': (R + 'PSD_Relaxed_Stand_Jump',
     [T + 'Movement_Jump_InPlace_WholeSequence', T + 'Movement_Jump_InPlace_Jump', T + 'Movement_Jump_InPlace_Loop', T + 'Movement_Jump_InPlace_PreLanding',
      T + 'Movement_Jump_fromRun_toRun', T + 'JumpRunForward', P + 'Midair_LowVel', P + 'Midair_FallingDown', P + 'Midair_FallingDownHighForwardVel', P + 'Midair_Flail'],
     ['PSD_Relaxed_Stand_Jump', 'PSD_Relaxed_Stand_WalkAndRun_Jump', 'PSD_Relaxed_Stand_Sprint_Jump', 'PSD_Relaxed_Stand_Jumps_FromTraversal']),
 'PSD_Sph_X_Lands_Light': (R + 'PSD_Relaxed_Stand_Run_Lands_Light',
     [T + 'Movement_Jump_InPlace_Landing', T + 'Movement_Jump_fromRun_toRun', P + 'RunningDrop_1m_Sprint2Sprint', P + 'RunningDrop_1m_Sprint2Idle'],
     ['PSD_Relaxed_Stand_Idle_Lands_Light', 'PSD_Relaxed_Stand_Walk_Lands_Light', 'PSD_Relaxed_Stand_Run_Lands_Light', 'PSD_Relaxed_Stand_Sprint_Lands_Light']),
 'PSD_Sph_X_Lands_Heavy': (R + 'PSD_Relaxed_Stand_Idle_Lands_Heavy',
     [P + 'StandingDrop_3m_Idle2Idle', P + 'RunningDrop_3m_Sprint2Idle', P + 'RunningDrop_Frontroll_HardLanding_Sprint2Sprint', T + 'Movement_Landing_Roll_toRun'],
     ['PSD_Relaxed_Stand_Idle_Lands_Heavy', 'PSD_Relaxed_Stand_Walk_Lands_Heavy', 'PSD_Relaxed_Stand_Run_Lands_Heavy', 'PSD_Relaxed_Stand_Sprint_Lands_Heavy']),
 'PSD_Sph_X_Crouch_Idles': (R + 'PSD_Relaxed_Crouch_Idles', [T + 'Sneak_Idle'], ['PSD_Relaxed_Crouch_Idles', 'PSD_Relaxed_Crouch_Walk_Stops']),
 'PSD_Sph_X_Crouch_Turns': (R + 'PSD_Relaxed_Crouch_TurnInPlace', [T + 'Sneak_Turn_Left90', T + 'Sneak_Turn_Right90'], ['PSD_Relaxed_Crouch_TurnInPlace']),
 'PSD_Sph_X_Crouch_Loops': (R + 'PSD_Relaxed_Crouch_Walk_Loops',
     [T + 'Sneak_Forward', T + 'Sneak_Back', T + 'Sneak_Left', T + 'Sneak_Right', T + 'Sneak_ForwardLeft', T + 'Sneak_ForwardRight', T + 'Sneak_BackLeft', T + 'Sneak_BackRight'],
     ['PSD_Relaxed_Crouch_Walk_Loops', 'PSD_Relaxed_Crouch_Walk_Starts', 'PSD_Relaxed_Crouch_Walk_Pivots']),
 'PSD_Sph_X_Slides': (R + 'PSD_Relaxed_Slide_FeetOut',
     [T + 'Movement_Run_n_Slide_Start', T + 'Movement_Run_n_Slide_Loop', T + 'Movement_Run_n_KneeSlide_Start', T + 'Movement_Run_n_KneeSlide_Loop',
      P + 'RunningSlide_Start', P + 'RunningSlide_Loop'],
     ['PSD_Relaxed_Slide_FeetOut', 'PSD_Relaxed_Slide_KneesOut']),
 'PSD_Sph_X_Slide_Exits': (R + 'PSD_Relaxed_Slide_FeetOut_ExitToSprint',
     [T + 'Movement_Run_n_Slide_End', T + 'Movement_Run_n_KneeSlide_End', P + 'RunningSlide_End'],
     ['PSD_Relaxed_Slide_FeetOut_ExitToCrouchIdle', 'PSD_Relaxed_Slide_FeetOut_ExitToCrouchWalk', 'PSD_Relaxed_Slide_FeetOut_ExitToRun',
      'PSD_Relaxed_Slide_FeetOut_ExitToSprint', 'PSD_Relaxed_Slide_FeetOut_ExitToStandIdle', 'PSD_Relaxed_Slide_FeetOut_ExitToWalk']),
}
LOOPS = {T + 'Movement_Jump_InPlace_Loop', P + 'Midair_LowVel', P + 'Midair_FallingDown', P + 'Midair_FallingDownHighForwardVel', P + 'Midair_Flail', T + 'Sneak_Idle',
         T + 'Sneak_Forward', T + 'Sneak_Back', T + 'Sneak_Left', T + 'Sneak_Right', T + 'Sneak_ForwardLeft', T + 'Sneak_ForwardRight', T + 'Sneak_BackLeft',
         T + 'Sneak_BackRight', T + 'Movement_Run_n_Slide_Loop', T + 'Movement_Run_n_KneeSlide_Loop', P + 'RunningSlide_Loop'}

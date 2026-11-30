# w_uwalk23.py (write, gated; project copy only): round 23 walk style. The forward walk database PSD_Sph_N_Walk_F_Loops held one loop
# (M_Neutral_Walk_Loop_F: 200 cm/s, 99 cm steps); at the requested 140-160 cm/s Motion Matching filled the walk with start / landing /
# run-to-walk clips (d20q / d23 recordings) - the "unnatural walk". The Unarmed forward walk loop (retargeted SphU_walk_fwd_loop: 147 cm/s,
# 76 cm steps, 116 steps/min, closer arms) matches that speed. It gets the curves the GASP / Sphirus layers read (contact_l/r from the
# foot speed, movedata_speed, enable_warping, Phase +-1 at right / left mid-stance), root lock like the Neutral loop, and a full-length
# PoseSearchBranchIn notify for PSD_Sph_N_Walk_F_Loops (how this project populates databases; never on copies).
import unreal as u
assert not u.get_editor_subsystem(u.UnrealEditorSubsystem).get_game_world(), 'PIE running'
AL = u.AnimationLibrary; AP = u.AnimPoseExtensions; EA = u.EditorAssetLibrary
o = u.AnimPoseEvaluationOptions(); o.set_editor_property('evaluation_type', u.AnimDataEvalType.RAW)
A = '/Game/Sphirus/Player/Anim/Unarmed/SphU_walk_fwd_loop'; DB = '/Game/Sphirus/Player/GASP/DB/PSD_Sph_N_Walk_F_Loops'; TR = 'SphN_Walk_F_Loops'
a = u.load_asset(A); db = u.load_asset(DB); ln = a.get_play_length(); N = int(round(ln * 60)); dt = ln / N
P = []
for k in range(N + 1):
    p = AP.get_anim_pose_at_time(a, k * dt, o); P.append({b: AP.get_bone_pose(p, b, u.AnimPoseSpaces.WORLD).translation for b in ('root', 'foot_l', 'foot_r')})
speed = (P[-1]['root'] - P[0]['root']).length() / ln
cont = {}
for f in ('foot_l', 'foot_r'):
    zmin = min(x[f].z for x in P); c = []
    for k in range(N + 1):
        k0, k1 = max(k - 1, 0), min(k + 1, N); v = ((P[k1][f] - P[k0][f]) * u.Vector(1, 1, 0)).length() / ((k1 - k0) * dt)
        c.append(1.0 if (v < 30.0 and P[k][f].z < zmin + 6.0) else 0.0)
    for k in range(1, N):                                   # remove single-frame flickers
        if c[k - 1] == c[k + 1] != c[k]: c[k] = c[k - 1]
    cont[f] = c
T = [k * dt for k in range(N + 1)]
for name in ('contact_l', 'contact_r', 'movedata_speed', 'enable_warping', 'Phase'):
    AL.remove_curve(a, name, False); AL.add_curve(a, name, u.RawCurveTrackTypes.RCT_FLOAT, False)
AL.add_float_curve_keys(a, 'contact_l', T, cont['foot_l']); AL.add_float_curve_keys(a, 'contact_r', T, cont['foot_r'])
AL.add_float_curve_keys(a, 'movedata_speed', T, [speed] * len(T)); AL.add_float_curve_keys(a, 'enable_warping', [0.0], [1.0])
ph_t, ph_v = [], []
for f, val in (('foot_l', -1.0), ('foot_r', 1.0)):
    c = cont[f]; k = 0
    while k <= N:
        if c[k] > 0.5:
            s = k
            while k <= N and c[k] > 0.5: k += 1
            ph_t.append((s + k - 1) / 2 * dt); ph_v.append(val)
        k += 1
order = sorted(range(len(ph_t)), key=lambda i: ph_t[i]); AL.add_float_curve_keys(a, 'Phase', [ph_t[i] for i in order], [ph_v[i] for i in order])
a.set_editor_property('enable_root_motion', True); a.set_editor_property('force_root_lock', True)
AL.remove_animation_notify_track(a, TR); AL.add_animation_notify_track(a, TR)
st = AL.add_animation_notify_state_event(a, TR, 0.0, float(ln), u.AnimNotifyState_PoseSearchBranchIn); st.set_editor_property('database', db)
print('UWALK23 speed %.0f len %.2f contactL %.0f%% R %.0f%% phase keys %d' % (speed, ln, 100 * sum(cont['foot_l']) / len(T), 100 * sum(cont['foot_r']) / len(T), len(ph_t)))
assert EA.save_loaded_asset(a, False); assert EA.save_loaded_asset(db, False)
print('UWALK23 db entries', [db.get_animation_asset(i).get_path_name() if db.get_animation_asset(i) else None for i in range(db.get_num_animation_assets())])

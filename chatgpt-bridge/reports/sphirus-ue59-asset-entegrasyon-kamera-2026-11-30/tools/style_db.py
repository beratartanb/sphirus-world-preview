# style_db.py (2026-11-30): locomotion STYLE databases for the existing ABP_Sph_GASP remap (CM_Keys -> CM_Vals), no second controller.
# For each style clip (project copies, reduced-sway variants): GASP clip contract curves (contact_l/r from foot speed+height, movedata_speed,
# enable_warping, Phase), root motion on + root lock like the Neutral loop, and a full-length PoseSearchBranchIn notify that fills a NEW
# database (schema PSS_Default, biases copied from PSD_Sph_N_Walk_F_Loops). Non-looping on purpose: vendor seams are 2-8 cm (2026-11-30).
# In memory only; save the returned packages with gsave_new.sh.
import unreal as u
AL = u.AnimationLibrary; AP = u.AnimPoseExtensions; EA = u.EditorAssetLibrary
o = u.AnimPoseEvaluationOptions(); o.set_editor_property('evaluation_type', u.AnimDataEvalType.RAW)
REF_DB = '/Game/Sphirus/Player/GASP/DB/PSD_Sph_N_Walk_F_Loops'
DBF = '/Game/Sphirus/Player/GASP/DB/Style'

def curves(a):
    ln = a.get_play_length(); N = int(round(ln * 60)); dt = ln / N
    P = []
    for k in range(N + 1):
        p = AP.get_anim_pose_at_time(a, k * dt, o); P.append({b: AP.get_bone_pose(p, b, u.AnimPoseSpaces.WORLD).translation for b in ('root', 'pelvis', 'foot_l', 'foot_r')})
    speed = (P[-1]['pelvis'] - P[0]['pelvis']).length() / ln
    cont = {}
    for f in ('foot_l', 'foot_r'):
        zmin = min(x[f].z for x in P); c = []
        for k in range(N + 1):
            k0, k1 = max(k - 1, 0), min(k + 1, N); v = ((P[k1][f] - P[k0][f]) * u.Vector(1, 1, 0)).length() / ((k1 - k0) * dt)
            c.append(1.0 if (v < max(30.0, 0.25 * speed) and P[k][f].z < zmin + (6.0 if speed < 250 else 9.0)) else 0.0)
        for k in range(1, N):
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
    order = sorted(range(len(ph_t)), key=lambda i: ph_t[i])
    if order: AL.add_float_curve_keys(a, 'Phase', [ph_t[i] for i in order], [ph_v[i] for i in order])
    a.set_editor_property('enable_root_motion', True); a.set_editor_property('force_root_lock', True)
    return {'speed': round(speed, 1), 'contact_l_pct': round(100 * sum(cont['foot_l']) / len(T)), 'contact_r_pct': round(100 * sum(cont['foot_r']) / len(T)), 'phase_keys': len(ph_t)}

def make_db(name):
    path = DBF + '/' + name
    if EA.does_asset_exist(path): return u.load_asset(path), False
    ref = u.load_asset(REF_DB)
    db = None
    try: db = u.AssetToolsHelpers.get_asset_tools().create_asset(name, DBF, u.PoseSearchDatabase, u.PoseSearchDatabaseFactory())
    except Exception: db = None
    if db is None:   # factory returns None from Python here (also seen 2026-09-25): duplicate the reference DB and clear its entries
        EA.make_directory(DBF); db = EA.duplicate_asset(REF_DB, path)
        for k in ('database_animation_assets', 'animation_assets', 'AnimationAssets'):
            try: db.set_editor_property(k, []); break
            except Exception: pass
        if db.get_num_animation_assets() != 0: raise RuntimeError('could not clear entries of ' + path)
    db.set_editor_property('schema', ref.get_editor_property('schema'))
    for n in ('continuing_pose_cost_bias', 'base_cost_bias', 'looping_cost_bias'):
        db.set_editor_property(n, ref.get_editor_property(n))
    return db, True

def wire(clip_path, db_name, track):
    a = u.load_asset(clip_path); info = curves(a)
    db, new = make_db(db_name)
    AL.remove_animation_notify_track(a, track); AL.add_animation_notify_track(a, track)
    st = AL.add_animation_notify_state_event(a, track, 0.0, float(a.get_play_length()), u.AnimNotifyState_PoseSearchBranchIn)
    st.set_editor_property('database', db)
    info['db'] = db.get_path_name(); info['db_new'] = new
    return info

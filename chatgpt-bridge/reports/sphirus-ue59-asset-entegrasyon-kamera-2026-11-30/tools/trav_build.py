# trav_build.py (2026-12-01, user: replace our traversal with the new packs' own animations, no mixing with our clips).
# Builds GASP-contract traversal montages (AC_Sph_Traversal: FrontLedge / BackFloor SkewWarp windows, warp point bone 'attach',
# sequence curve 'distance_from_ledge') from project copies of Parkour Vol2 / Ultimate Traversal clips:
#   * optional vertical root extraction for in-place step clips (root z follows the pelvis rise, root children re-expressed)
#   * 'attach' bone baked = front-ledge contact point (hands' mean y at contact, obstacle top z) in component space
#   * windows from the clip's own contacts: FrontLedge [0, t_top] (approach + hand/foot plant up to the body reaching the top),
#     BackFloor [t_leave, t_land] for vaults; distance_from_ledge = y_edge - root_y
# In memory only; save the returned packages with gsave_new.sh.
import unreal as u
AL = u.AnimationLibrary; AP = u.AnimPoseExtensions; EA = u.EditorAssetLibrary
o = u.AnimPoseEvaluationOptions(); o.set_editor_property('evaluation_type', u.AnimDataEvalType.RAW)
MDIR = '/Game/Sphirus/Player/Traversal/Montages'

def _W(p, b): return AP.get_bone_pose(p, b, u.AnimPoseSpaces.WORLD).translation

def _frames(a):
    n = AL.get_num_frames(a); T = a.get_play_length(); return n, T, [min(f * T / n, T) for f in range(n + 1)]

def extract_root_z(a, top, t_end):
    """Root z := clamp(pelvis_z - pelvis_z0, 0, top) (in-place step clips); children of root keep their component pose."""
    n, T, ts = _frames(a)
    poses = [AP.get_anim_pose_at_time(a, t, o) for t in ts]
    pz0 = _W(poses[0], 'pelvis').z
    root = [AL.get_bone_pose_for_frame(a, 'root', f, False) for f in range(n + 1)]
    newz = [max(0.0, min(top, _W(poses[f], 'pelvis').z - pz0)) if ts[f] <= t_end else top for f in range(n + 1)]
    ctl = a.get_editor_property('controller')
    dz = [newz[f] - root[f].translation.z for f in range(n + 1)]
    ctl.set_bone_track_keys('root', [u.Vector(r.translation.x, r.translation.y, z) for r, z in zip(root, newz)], [r.rotation for r in root], [r.scale3d for r in root])
    for b in ('pelvis', 'ik_foot_root', 'ik_hand_root', 'attach', 'interaction', 'center_of_mass'):
        try: loc = [AL.get_bone_pose_for_frame(a, b, f, False) for f in range(n + 1)]
        except Exception: continue
        if b not in [str(x) for x in AL.get_animation_track_names(a)]: continue
        ctl.set_bone_track_keys(b, [u.Vector(x.translation.x, x.translation.y, x.translation.z - d) for x, d in zip(loc, dz)], [x.rotation for x in loc], [x.scale3d for x in loc])
    a.set_editor_property('enable_root_motion', True)

def extract_root_xyz(a, zmin=0.0):
    """In-place clips (PAS2 rolls/dives/hang mantles): root := pelvis travel since frame 0 (xy free, z clamped >= zmin), so the capsule
    follows the body under root motion; root children re-expressed so the component pose is unchanged. Returns final (dx, dy, dz)."""
    n, T, ts = _frames(a)
    poses = [AP.get_anim_pose_at_time(a, t, o) for t in ts]
    p0 = _W(poses[0], 'pelvis')
    root = [AL.get_bone_pose_for_frame(a, 'root', f, False) for f in range(n + 1)]
    new = []
    for f in range(n + 1):
        p = _W(poses[f], 'pelvis'); new.append(u.Vector(p.x - p0.x, p.y - p0.y, max(zmin, p.z - p0.z)))
    ctl = a.get_editor_property('controller')
    d = [u.Vector(nv.x - r.translation.x, nv.y - r.translation.y, nv.z - r.translation.z) for nv, r in zip(new, root)]
    ctl.set_bone_track_keys('root', new, [r.rotation for r in root], [r.scale3d for r in root])
    have = [str(x) for x in AL.get_animation_track_names(a)]
    for b in ('pelvis', 'ik_foot_root', 'ik_hand_root', 'attach', 'interaction', 'center_of_mass'):
        if b not in have: continue
        loc = [AL.get_bone_pose_for_frame(a, b, f, False) for f in range(n + 1)]
        ctl.set_bone_track_keys(b, [u.Vector(x.translation.x - dd.x, x.translation.y - dd.y, x.translation.z - dd.z) for x, dd in zip(loc, d)], [x.rotation for x in loc], [x.scale3d for x in loc])
    a.set_editor_property('enable_root_motion', True)
    return (round(new[-1].x), round(new[-1].y), round(new[-1].z))

def analyse(a, kind):
    n, T, ts = _frames(a)
    P = [AP.get_anim_pose_at_time(a, t, o) for t in ts]
    rz = [_W(p, 'root').z for p in P]; ry = [_W(p, 'root').y for p in P]
    top = max(rz) if kind == 'vault' else rz[-1]
    i_top = next(i for i in range(n + 1) if rz[i] >= top - 3.0)
    hy = 0.5 * (_W(P[i_top], 'hand_l').y + _W(P[i_top], 'hand_r').y)
    res = {'T': T, 'top': top, 't_top': ts[i_top], 'y_edge': min(hy, ry[i_top]), 'ry': ry, 'ts': ts, 'n': n}
    if kind == 'vault':
        i_leave = max(i for i in range(n + 1) if rz[i] >= top - 3.0)
        i_land = next((i for i in range(i_leave, n + 1) if rz[i] <= 2.0), n)
        res.update(t_leave=ts[i_leave], t_land=ts[i_land])
    return res

def bake_attach_and_curve(a, r):
    n = r['n']; ts = r['ts']
    root = [AL.get_bone_pose_for_frame(a, 'root', f, False) for f in range(n + 1)]
    if 'attach' in [str(x) for x in AL.get_animation_track_names(a)] or True:
        ctl = a.get_editor_property('controller')
        loc = [u.Vector(0.0 - x.translation.x, r['y_edge'] - x.translation.y, r['top'] - x.translation.z) for x in root]
        try: ctl.set_bone_track_keys('attach', loc, [u.Quat(0, 0, 0, 1) for _ in loc], [u.Vector(1, 1, 1) for _ in loc])
        except Exception as e: return 'attach track failed: %s' % e
    AL.remove_curve(a, 'distance_from_ledge', False); AL.add_curve(a, 'distance_from_ledge', u.RawCurveTrackTypes.RCT_FLOAT, False)
    AL.add_float_curve_keys(a, 'distance_from_ledge', ts, [r['y_edge'] - y for y in r['ry']])
    return 'ok'

def _warp(m, track, t0, t1, target, bone):
    st = AL.add_animation_notify_state_event(m, track, float(t0), float(max(0.05, t1 - t0)), u.AnimNotifyState_MotionWarping)
    rm = u.new_object(u.RootMotionModifier_SkewWarp, st)
    rm.set_editor_property('warp_target_name', target)
    rm.set_editor_property('warp_translation', True); rm.set_editor_property('ignore_z_axis', False); rm.set_editor_property('warp_rotation', True)
    if bone:
        rm.set_editor_property('warp_point_anim_provider', u.WarpPointAnimProvider.BONE); rm.set_editor_property('warp_point_anim_bone_name', bone)
    st.set_editor_property('root_motion_modifier', rm)
    return st

def make_montage(seq_path, name, kind, seg_end=None):
    a = u.load_asset(seq_path); r = analyse(a, kind)
    ok = bake_attach_and_curve(a, r)
    dst = MDIR + '/' + name
    if EA.does_asset_exist(dst): EA.delete_asset(dst)
    f = u.AnimMontageFactory(); f.set_editor_property('source_animation', a)
    m = u.AssetToolsHelpers.get_asset_tools().create_asset(name, MDIR, u.AnimMontage, f)
    if m is None: raise RuntimeError('montage factory returned None for ' + name)
    if seg_end:
        tr = m.get_editor_property('slot_anim_tracks'); at = tr[0].get_editor_property('anim_track'); segs = at.get_editor_property('anim_segments')
        s0 = segs[0]; ns = u.AnimSegment()
        for p in ('anim_reference', 'anim_start_time', 'anim_play_rate', 'looping_count'):
            ns.set_editor_property(p, s0.get_editor_property(p))
        ns.set_editor_property('anim_end_time', float(seg_end))
        at.set_editor_property('anim_segments', [ns]); t0 = tr[0]; t0.set_editor_property('anim_track', at)
        m.set_editor_property('slot_anim_tracks', [t0])
    for b in ('blend_in', 'blend_out'):
        bl = m.get_editor_property(b); bl.set_editor_property('blend_time', 0.25); m.set_editor_property(b, bl)
    AL.add_animation_notify_track(m, 'Warp')
    _warp(m, 'Warp', 0.0, r['t_top'], 'FrontLedge', 'attach')
    if kind == 'vault': _warp(m, 'Warp', r['t_leave'], r['t_land'], 'BackFloor', None)
    info = {k: (round(v, 3) if isinstance(v, float) else v) for k, v in r.items() if k not in ('ry', 'ts')}
    info.update(montage=dst, attach=ok)
    return m, info

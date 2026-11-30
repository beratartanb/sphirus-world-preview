# loco_g.py (2026-12-01, user: walk/run/sprint FROM Girl Walk&Run, fit the rest of the character to them).
# Builds loop clips /Game/Sphirus/Player/Anim/GirlWalk/Loco/SphG_Loco_{Walk,Run,Sprint} from the project copies:
#  - seam closure: the end-vs-start residual of every local bone rotation (and pelvis translation) is spread linearly over the cycle,
#    so the last key equals the first (clips carry the duplicate end frame: end pose is closer to frame 0 than frame 1);
#  - ik_foot_l/r re-baked = FK feet (driver LegIK), GASP contract curves (style_db.curves), loop True, root motion + root lock.
import unreal as u, math
AL = u.AnimationLibrary; AP = u.AnimPoseExtensions; EA = u.EditorAssetLibrary
o = u.AnimPoseEvaluationOptions(); o.set_editor_property('evaluation_type', u.AnimDataEvalType.RAW)
SRC = {'Walk': '/Game/Sphirus/Player/Anim/GirlWalk/Sway/SphG_Walk_Cool_SwB', 'Run': '/Game/Sphirus/Player/Anim/GirlWalk/SphG_Run',
       'Sprint': '/Game/Sphirus/Player/Anim/GirlWalk/SphG_Sprint'}
DST = '/Game/Sphirus/Player/Anim/GirlWalk/Loco/'
CLOSE = {'Walk': True, 'Run': True, 'Sprint': False}

def close_seam(c):
    n = AL.get_num_frames(c)
    names = [str(x) for x in AL.get_animation_track_names(c)]
    ctl = c.get_editor_property('controller')
    for b in names:
        if b == 'root' or b.startswith('ik_'): continue
        loc = [AL.get_bone_pose_for_frame(c, b, f, False) for f in range(n + 1)]
        q0 = loc[0].rotation; qT = loc[n].rotation
        if q0.x * qT.x + q0.y * qT.y + q0.z * qT.z + q0.w * qT.w < 0: qT = u.Quat(-qT.x, -qT.y, -qT.z, -qT.w)
        d = q0 * qT.inversed(); d.normalize()
        rots = []
        for f in range(n + 1):
            w = f / float(n); qd = u.MathLibrary.quat_slerp(u.Quat(0, 0, 0, 1), d, w); q = qd * loc[f].rotation; q.normalize(); rots.append(q)
        if b == 'pelvis':
            dt = loc[0].translation - loc[n].translation
            tr = [loc[f].translation + dt * (f / float(n)) for f in range(n + 1)]
        else:
            tr = [x.translation for x in loc]
        ctl.set_bone_track_keys(b, tr, rots, [x.scale3d for x in loc])

def bake_ik(c):
    n = AL.get_num_frames(c); T = c.get_play_length(); tk = {'ik_foot_l': ([], []), 'ik_foot_r': ([], [])}
    for f in range(n + 1):
        p = AP.get_anim_pose_at_time(c, min(f * T / n, T), o); R = AP.get_bone_pose(p, 'ik_foot_root', u.AnimPoseSpaces.WORLD)
        for ik, fb in (('ik_foot_l', 'foot_l'), ('ik_foot_r', 'foot_r')):
            x = u.MathLibrary.compose_transforms(AP.get_bone_pose(p, fb, u.AnimPoseSpaces.WORLD), u.MathLibrary.invert_transform(R))
            tk[ik][0].append(x.translation); tk[ik][1].append(x.rotation)
    ctl = c.get_editor_property('controller')
    for ik, (pp, rr) in tk.items(): ctl.set_bone_track_keys(ik, pp, rr, [u.Vector(1, 1, 1) for _ in pp])

def build(curves_fn):
    out = {}
    for k, s in SRC.items():
        dst = DST + 'SphG_Loco_' + k
        if EA.does_asset_exist(dst): EA.delete_asset(dst)
        c = EA.duplicate_asset(s, dst)
        if CLOSE[k]: close_seam(c)
        bake_ik(c)
        AL.remove_animation_notify_track(c, 'SphStyle_Fear'); AL.remove_animation_notify_track(c, 'SphStyle_Stealth')
        info = curves_fn(c)
        c.set_editor_property('loop', True)
        out[k] = dict(info, path=dst, len=round(c.get_play_length(), 3))
    return out

# ---- 2026-12-01 b: in-place updates (keep the asset objects the databases reference) ----
def copy_tracks(src, dst):
    """Copy every bone track of src into dst (same frame count). Used to swap the walk loop to another sway level in place."""
    n = AL.get_num_frames(src); assert n == AL.get_num_frames(dst), 'frame count differs'
    ctl = dst.get_editor_property('controller')
    for b in [str(x) for x in AL.get_animation_track_names(src)]:
        loc = [AL.get_bone_pose_for_frame(src, b, f, False) for f in range(n + 1)]
        ctl.set_bone_track_keys(b, [x.translation for x in loc], [x.rotation for x in loc], [x.scale3d for x in loc])

def _w(p, b): return AP.get_bone_pose(p, b, u.AnimPoseSpaces.WORLD)

def reduce_bob(c, k):
    """Scale the pelvis vertical oscillation (around its cycle mean) by k. Feet: planted frames keep their original position,
    swing/flight frames move down/up with the pelvis (whole-body lower bounce, not tucked legs). Legs re-solved two-bone, knee plane
    from the original pose; thigh/calf/foot local rotations written; ik_foot re-baked by the caller."""
    n = AL.get_num_frames(c); T = c.get_play_length()
    orig = [AP.get_anim_pose_at_time(c, min(f * T / n, T), o) for f in range(n + 1)]
    pel = [AL.get_bone_pose_for_frame(c, 'pelvis', f, False) for f in range(n + 1)]
    zs = [p.translation.z for p in pel]; zm = sum(zs) / len(zs)
    dz = [(z - zm) * (k - 1.0) for z in zs]
    ctl = c.get_editor_property('controller')
    ctl.set_bone_track_keys('pelvis', [u.Vector(p.translation.x, p.translation.y, p.translation.z + d) for p, d in zip(pel, dz)], [p.rotation for p in pel], [p.scale3d for p in pel])
    new = [AP.get_anim_pose_at_time(c, min(f * T / n, T), o) for f in range(n + 1)]
    MLb = u.MathLibrary
    for side in ('l', 'r'):
        th, ca, fo = 'thigh_' + side, 'calf_' + side, 'foot_' + side
        fz = [_w(p, fo).translation.z for p in orig]; lo = min(fz)
        th_l = [AL.get_bone_pose_for_frame(c, th, f, False) for f in range(n + 1)]
        ca_l = [AL.get_bone_pose_for_frame(c, ca, f, False) for f in range(n + 1)]
        fo_l = [AL.get_bone_pose_for_frame(c, fo, f, False) for f in range(n + 1)]
        rt, rc, rf = [], [], []
        for i in range(n + 1):
            O_ = orig[i]; Q = new[i]
            cw = min(1.0, max(0.0, (lo + 10.0 - fz[i]) / 8.0))          # 1 planted (<= lo+2), 0 in the air (>= lo+10)
            H0 = _w(O_, th).translation; K0 = _w(O_, ca).translation; F0 = _w(O_, fo)
            a = (K0 - H0).length(); b = (F0.translation - K0).length()
            H = _w(Q, th).translation
            Tt = F0.translation + u.Vector(0, 0, dz[i] * (1.0 - cw))
            dv = Tt - H; d = min(max(dv.length(), 1e-3), a + b - 0.05); uu = dv * (1.0 / max(dv.length(), 1e-3))
            pv = K0 - H0; pv = pv - uu * (pv.x * uu.x + pv.y * uu.y + pv.z * uu.z); pv = pv * (1.0 / max(pv.length(), 1e-4))
            x = (a * a - b * b + d * d) / (2 * d); h = math.sqrt(max(a * a - x * x, 0.0))
            K = H + uu * x + pv * h; Fp = H + uu * d
            qth = MLb.quat_find_between_vectors(K0 - H0, K - H) * _w(O_, th).rotation
            qca = MLb.quat_find_between_vectors(F0.translation - K0, Fp - K) * _w(O_, ca).rotation
            l1 = _w(Q, 'pelvis').rotation.inversed() * qth; l1.normalize()
            l2 = qth.inversed() * qca; l2.normalize()
            l3 = qca.inversed() * F0.rotation; l3.normalize()
            rt.append(l1); rc.append(l2); rf.append(l3)
        for bn, loc, rots in ((th, th_l, rt), (ca, ca_l, rc), (fo, fo_l, rf)):
            ctl.set_bone_track_keys(bn, [x.translation for x in loc], rots, [x.scale3d for x in loc])
    return round(max(zs) - min(zs), 1), round((max(zs) - min(zs)) * k, 1)

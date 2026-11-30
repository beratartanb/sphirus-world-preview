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

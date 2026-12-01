# yaw_norm.py (exec'd in the editor): ROOT YAW CONTRACT for root-motion clips. Measured 2026-12-01 (audit_yaw.py): PAS2 DropDownToClimb_Idle2BracedHang
# turns the body 170 deg while the root keeps yaw 0, so every following clip is 180 deg off relative to the capsule (join residual 64 cm; 13 cm
# once the yaw is accounted for). yaw_norm(path) makes the root yaw follow the hip-line heading (relative to frame 0, unwrapped, smoothed) and
# re-expresses the root children so the component-space pose is unchanged.
import unreal as u, math
AL = u.AnimationLibrary; AP = u.AnimPoseExtensions; ML = u.MathLibrary
_o = u.AnimPoseEvaluationOptions(); _o.set_editor_property('extract_root_motion', False)
def yaw_norm(path, smooth=3, dry=False):
    a = u.load_asset(path); n = AL.get_num_frames(a); L = a.get_play_length(); ts = [L * f / max(1, n) for f in range(n + 1)]
    P = [AP.get_anim_pose_at_time(a, t, _o) for t in ts]
    def W(p, b): return AP.get_bone_pose(p, b, u.AnimPoseSpaces.WORLD)
    head = []
    for p in P:
        l = W(p, 'thigh_l').translation; r = W(p, 'thigh_r').translation; head.append(math.degrees(math.atan2(r.y - l.y, r.x - l.x)))
    un = [0.0]
    for i in range(1, len(head)):
        d = (head[i] - head[i - 1] + 180.0) % 360.0 - 180.0; un.append(un[-1] + d)
    k = smooth; sm = [sum(un[max(0, i - k):min(len(un), i + k + 1)]) / len(un[max(0, i - k):min(len(un), i + k + 1)]) for i in range(len(un))]
    sm = [x - sm[0] for x in sm]; sm[-1] = un[-1] - un[0] if abs(un[-1] - un[0] - sm[-1]) < 12 else sm[-1]
    res = {'clip': path.split('/')[-1], 'yaw_end': round(sm[-1], 1), 'frames': n + 1}
    if dry or abs(sm[-1]) < 20: res['changed'] = False; return res
    have = [str(x) for x in AL.get_animation_track_names(a)]
    root = [AL.get_bone_pose_for_frame(a, 'root', f, False) for f in range(n + 1)]
    newroot = []
    for f in range(n + 1):
        q = ML.compose_rotators(root[f].rotation.rotator(), u.Rotator(0.0, 0.0, sm[f])) if False else None
        rr = root[f].rotation.rotator(); nr = u.Rotator(rr.roll, rr.pitch, rr.yaw + sm[f])
        newroot.append(u.Transform(root[f].translation, nr, root[f].scale3d))
    ctl = a.get_editor_property('controller')
    kids = {}
    for b in ('pelvis', 'ik_foot_root', 'ik_hand_root', 'attach', 'interaction', 'center_of_mass'):
        if b not in have: continue
        loc = [AL.get_bone_pose_for_frame(a, b, f, False) for f in range(n + 1)]; out = []
        for f in range(n + 1):
            world = ML.compose_transforms(loc[f], root[f]); out.append(ML.make_relative_transform(world, newroot[f]))
        kids[b] = out
    ctl.set_bone_track_keys('root', [t.translation for t in newroot], [t.rotation for t in newroot], [t.scale3d for t in newroot])
    for b, out in kids.items(): ctl.set_bone_track_keys(b, [t.translation for t in out], [t.rotation for t in out], [t.scale3d for t in out])
    a.set_editor_property('enable_root_motion', True); a.modify(); res['changed'] = True
    return res

def yaw_scale(path, target):
    """Scale the root yaw track so the clip ends exactly at `target` deg (a measured 173.6 deg turn is a 180 deg turn; the 6 deg skew moves every
    following lateral step off the ledge line). Children re-expressed, component pose unchanged."""
    a = u.load_asset(path); n = AL.get_num_frames(a)
    root = [AL.get_bone_pose_for_frame(a, 'root', f, False) for f in range(n + 1)]
    y0 = root[0].rotation.rotator().yaw; ys = [0.0]
    for f in range(1, n + 1):
        d = (root[f].rotation.rotator().yaw - root[f - 1].rotation.rotator().yaw + 180.0) % 360.0 - 180.0; ys.append(ys[-1] + d)
    if abs(ys[-1]) < 1.0: return {'clip': path.split('/')[-1], 'changed': False}
    k = target / ys[-1]; have = [str(x) for x in AL.get_animation_track_names(a)]; newroot = []
    for f in range(n + 1):
        rr = root[f].rotation.rotator(); newroot.append(u.Transform(root[f].translation, u.Rotator(rr.roll, rr.pitch, y0 + ys[f] * k), root[f].scale3d))
    kids = {}
    for b in ('pelvis', 'ik_foot_root', 'ik_hand_root', 'attach', 'interaction', 'center_of_mass'):
        if b not in have: continue
        loc = [AL.get_bone_pose_for_frame(a, b, f, False) for f in range(n + 1)]
        kids[b] = [ML.make_relative_transform(ML.compose_transforms(loc[f], root[f]), newroot[f]) for f in range(n + 1)]
    ctl = a.get_editor_property('controller')
    ctl.set_bone_track_keys('root', [t.translation for t in newroot], [t.rotation for t in newroot], [t.scale3d for t in newroot])
    for b, out in kids.items(): ctl.set_bone_track_keys(b, [t.translation for t in out], [t.rotation for t in out], [t.scale3d for t in out])
    a.modify(); return {'clip': path.split('/')[-1], 'from': round(ys[-1], 1), 'to': target, 'changed': True}

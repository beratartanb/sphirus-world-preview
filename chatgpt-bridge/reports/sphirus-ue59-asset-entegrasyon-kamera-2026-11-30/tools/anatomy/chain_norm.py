# chain_norm.py (exec'd in the editor): CHAIN ROOT CONTRACT for the zone clips (root-motion montages played one after another).
# Root cause measured 2026-12-01 (visual pass): the pack clips use different root bases (root on the ground, on the ledge, at the start point of an
# in-place clip ...). BP_Sph_TravZone compensated every join with a capsule shift (183 joins: 70 over 30 cm, 13 over 120 cm, max 764 cm) applied over
# the 0.1 s montage blend; shift and pose blend are never exactly in phase, so body and hands swing 20-35 cm at every transition.
# Contract: the root travels UNDER THE PELVIS (xy = pelvis xy, z = pelvis z - H0, lightly smoothed, exact at the first and last frame). Two clips that
# are pose-continuous are then root-continuous: no shift, the montage blend is a plain pose blend, the capsule (and the camera) follows the body.
# Only the root track and the root's children are rewritten; the component-space pose is unchanged.
import unreal as u, math
AL = u.AnimationLibrary; AP = u.AnimPoseExtensions
_o = u.AnimPoseEvaluationOptions(); _o.set_editor_property('extract_root_motion', False)
H0 = 90.0
def _smooth(xs, k):
    n = len(xs); return [sum(xs[max(0, i - k):min(n, i + k + 1)]) / len(xs[max(0, i - k):min(n, i + k + 1)]) for i in range(n)]
def chain_norm(path, k=3, pin=8, dry=False):
    a = u.load_asset(path); n = AL.get_num_frames(a); L = a.get_play_length(); ts = [L * f / max(1, n) for f in range(n + 1)]
    P = [AP.get_anim_pose_at_time(a, t, _o) for t in ts]
    R = [AP.get_bone_pose(p, 'root', u.AnimPoseSpaces.WORLD) for p in P]; PE = [AP.get_bone_pose(p, 'pelvis', u.AnimPoseSpaces.WORLD).translation for p in P]
    T = [[pe.x, pe.y, pe.z - H0] for pe in PE]
    S = [_smooth([t[i] for t in T], k) for i in range(3)]
    N = len(T); out = []
    for f in range(N):
        w0 = max(0.0, 1.0 - f / float(pin)); w1 = max(0.0, 1.0 - (N - 1 - f) / float(pin))
        out.append([S[i][f] + (T[0][i] - S[i][0]) * w0 + (T[-1][i] - S[i][-1]) * w1 for i in range(3)])
    # correction in the local frame of the old root
    C = []
    for f in range(N):
        inv = R[f].inverse(); C.append(u.MathLibrary.transform_location(inv, u.Vector(*out[f])))
    mx = max(math.sqrt(c.x * c.x + c.y * c.y + c.z * c.z) for c in C)
    res = {'clip': path.split('/')[-1], 'frames': N, 'max': round(mx, 1), 'first': [round(C[0].x), round(C[0].y), round(C[0].z)], 'last': [round(C[-1].x), round(C[-1].y), round(C[-1].z)]}
    if mx < 1.0 or dry: res['changed'] = False; return res
    root = [AL.get_bone_pose_for_frame(a, 'root', f, False) for f in range(N)]
    ctl = a.get_editor_property('controller')
    ctl.set_bone_track_keys('root', [u.Vector(*out[f]) for f in range(N)], [r.rotation for r in root], [r.scale3d for r in root])
    have = [str(x) for x in AL.get_animation_track_names(a)]
    for b in ('pelvis', 'ik_foot_root', 'ik_hand_root', 'attach', 'interaction', 'center_of_mass'):
        if b not in have: continue
        loc = [AL.get_bone_pose_for_frame(a, b, f, False) for f in range(N)]
        ctl.set_bone_track_keys(b, [u.Vector(x.translation.x - C[f].x, x.translation.y - C[f].y, x.translation.z - C[f].z) for f, x in enumerate(loc)], [x.rotation for x in loc], [x.scale3d for x in loc])
    a.set_editor_property('enable_root_motion', True); a.modify(); res['changed'] = True
    # verify: the pelvis must be where it was (component space), and sit over the new root
    P2 = [AP.get_anim_pose_at_time(a, t, _o) for t in (ts[0], ts[N // 2], ts[-1])]; err = 0.0
    for p2, f in zip(P2, (0, N // 2, N - 1)):
        q = AP.get_bone_pose(p2, 'pelvis', u.AnimPoseSpaces.WORLD).translation; err = max(err, math.sqrt((q.x - PE[f].x) ** 2 + (q.y - PE[f].y) ** 2 + (q.z - PE[f].z) ** 2))
    res['pose_err'] = round(err, 3)
    return res

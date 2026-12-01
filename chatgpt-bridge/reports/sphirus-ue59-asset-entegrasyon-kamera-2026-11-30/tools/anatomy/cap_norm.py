# cap_norm.py (exec'd in the editor): CAPSULE CONTRACT for clips that run under the CharacterMovement capsule (Motion Matching databases).
# Root cause measured 2026-12-01 (audit_clips.py): pack jump / air / land / slide clips are IN-PLACE with the body travel baked into the pelvis
# (Jump_InPlace: feet up to 125 cm above the root; Jump loop feet 121 cm above; RunningSlide_Start pelvis 745 cm ahead of the root; drops: feet 46-100 cm
# below). Under the capsule the physics already moves the body, so the baked travel is ADDED on top (too-high jump, body sunk in the floor after
# landing, mesh ahead of the capsule).
# Contract: the root stays under the body: vertical = lowest ankle height near its planted height (9 cm), horizontal = pelvis within ~25 cm of the root.
# The correction is moved onto the root track (ignored by the capsule in MM), the component-space pose is unchanged.
import unreal as u, math
AL = u.AnimationLibrary; AP = u.AnimPoseExtensions
_o = u.AnimPoseEvaluationOptions(); _o.set_editor_property('extract_root_motion', False)
def _soft(v, lo, hi): return v - hi if v > hi else (v - lo if v < lo else 0.0)
def _smooth(xs, k):
    n = len(xs); return [sum(xs[max(0, i - k):min(n, i + k + 1)]) / len(xs[max(0, i - k):min(n, i + k + 1)]) for i in range(n)]
def cap_norm(path, ankle=9.0, zlo=-5.0, zhi=10.0, xy=25.0, dry=False):
    a = u.load_asset(path); n = AL.get_num_frames(a); L = a.get_play_length(); ts = [L * f / max(1, n) for f in range(n + 1)]
    P = [AP.get_anim_pose_at_time(a, t, _o) for t in ts]
    def W(p, b): return AP.get_bone_pose(p, b, u.AnimPoseSpaces.WORLD)
    cz, cx, cy = [], [], []
    for p in P:
        r = W(p, 'root'); inv = r.inverse()
        pe = u.MathLibrary.transform_location(inv, W(p, 'pelvis').translation)
        def Z(b): return u.MathLibrary.transform_location(inv, W(p, b).translation).z
        # lowest body point (rolls / lying phases: not the feet): bone height minus its usual clearance above the ground
        g = min(min(Z('foot_l'), Z('foot_r')) - ankle, min(Z('ball_l'), Z('ball_r')) - 3.0, pe.z - 14.0, min(Z('calf_l'), Z('calf_r')) - 7.0, min(Z('hand_l'), Z('hand_r')) - 4.0, Z('head') - 12.0)
        cz.append(_soft(g, zlo, zhi))
        d = math.hypot(pe.x, pe.y - 5.0); k = max(0.0, d - xy) / d if d > 1e-3 else 0.0
        cx.append(pe.x * k); cy.append((pe.y - 5.0) * k)
    loop = bool(a.get_editor_property('loop'))
    if loop:   # a loop gets one constant correction (no drift over the seam)
        cz = [sum(cz) / len(cz)] * len(cz); cx = [sum(cx) / len(cx)] * len(cx); cy = [sum(cy) / len(cy)] * len(cy)
    else:
        cz = _smooth(cz, 2); cx = _smooth(cx, 4); cy = _smooth(cy, 4)
    mx = max(max(abs(v) for v in cz), max(abs(v) for v in cx), max(abs(v) for v in cy))
    res = {'clip': path.split('/')[-1], 'frames': n + 1, 'max_corr': round(mx, 1), 'z': [round(min(cz)), round(max(cz))], 'fwd': [round(min(cy)), round(max(cy))], 'loop': loop}
    if mx < 3.0 or dry: res['changed'] = False; return res
    root = [AL.get_bone_pose_for_frame(a, 'root', f, False) for f in range(n + 1)]
    ctl = a.get_editor_property('controller'); newr = []
    for f in range(n + 1):
        c = u.Vector(cx[f], cy[f], cz[f]); w = u.MathLibrary.transform_direction(root[f], c); t = root[f].translation
        newr.append(u.Vector(t.x + w.x, t.y + w.y, t.z + w.z))
    ctl.set_bone_track_keys('root', newr, [r.rotation for r in root], [r.scale3d for r in root])
    have = [str(x) for x in AL.get_animation_track_names(a)]
    for b in ('pelvis', 'ik_foot_root', 'ik_hand_root', 'attach', 'interaction', 'center_of_mass'):
        if b not in have: continue
        loc = [AL.get_bone_pose_for_frame(a, b, f, False) for f in range(n + 1)]
        ctl.set_bone_track_keys(b, [u.Vector(x.translation.x - cx[f], x.translation.y - cy[f], x.translation.z - cz[f]) for f, x in enumerate(loc)], [x.rotation for x in loc], [x.scale3d for x in loc])
    a.set_editor_property('enable_root_motion', True); a.modify(); res['changed'] = True
    return res

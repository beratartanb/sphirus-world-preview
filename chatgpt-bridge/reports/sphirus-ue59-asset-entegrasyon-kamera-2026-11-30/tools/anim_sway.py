# anim_sway.py (2026-11-30, asset intake): clip-level body-line metrics + reduced-hip-sway variants for walk/run loops.
# Import in an editor Python call:  exec(open(<this file>).read()) then measure(seq) / make_variant(src, dst_folder, name, k)
# Metrics (component space of the anim, UE mannequin frame: forward = travel direction from root/pelvis motion):
#   lat    pelvis lateral offset to the travel line, peak-to-peak cm (per stride, mean over strides)
#   roll   hip line (thigh_l -> thigh_r) tilt, peak-to-peak deg
#   hyaw   hip line yaw vs the lateral axis, peak-to-peak deg
#   cyaw   chest line (upperarm_l -> upperarm_r) yaw, peak-to-peak deg;  ctr = corr(hyaw, cyaw) (< 0 = counter-rotation)
#   bob    pelvis vertical peak-to-peak cm;  speed cm/s (root+pelvis travel / length);  cad steps/min (foot height minima)
# Variant: pelvis lateral offset, roll and yaw oscillation scaled by k around their clip mean; spine_01 gets the inverse rotation
# delta so the chest keeps its original world orientation; ik_foot_l/r are baked from the ORIGINAL feet so the runtime leg IK keeps
# the planted feet where the source had them (driver ABP runs LegIK to ik_foot). Vendor sources are never edited (duplicate first).
import unreal as u, math
L = u.AnimationLibrary; AP = u.AnimPoseExtensions
_O = u.AnimPoseEvaluationOptions(); _O.set_editor_property('evaluation_type', u.AnimDataEvalType.RAW)

def _poses(seq):
    n = L.get_num_frames(seq); T = seq.get_play_length(); fr = T / max(n, 1)
    return n, T, [AP.get_anim_pose_at_time(seq, min(f * fr, T), _O) for f in range(n + 1)]

def _w(p, b): return AP.get_bone_pose(p, b, u.AnimPoseSpaces.WORLD)

def _pp(v):
    return (max(v) - min(v)) if v else 0.0

def _unwrap(a):
    # angles relative to their circular mean, wrapped to [-180, 180]
    sx = sum(math.cos(math.radians(x)) for x in a); sy = sum(math.sin(math.radians(x)) for x in a); m = math.degrees(math.atan2(sy, sx))
    return [((x - m + 180.0) % 360.0) - 180.0 for x in a]

def measure(seq, bones=None):
    n, T, ps = _poses(seq)
    pel = [_w(p, 'pelvis').translation for p in ps]
    root = [_w(p, 'root').translation for p in ps]
    d = pel[-1] - pel[0]   # pelvis WORLD pose already contains the root motion
    dist = math.hypot(d.x, d.y)
    if dist < 5: fwd = u.Vector(0, 1, 0)
    else: fwd = u.Vector(d.x / dist, d.y / dist, 0)
    lat_ax = u.Vector(fwd.y, -fwd.x, 0)   # right of travel
    def dot(a, b): return a.x * b.x + a.y * b.y + a.z * b.z
    lat = []; bob = []; roll = []; hyaw = []; cyaw = []; fl = []; fr_ = []
    for i, p in enumerate(ps):
        rel = pel[i] - root[i]
        lat.append(dot(rel, lat_ax)); bob.append(pel[i].z)
        tl = _w(p, 'thigh_l').translation; tr = _w(p, 'thigh_r').translation; h = tr - tl
        hl = math.hypot(dot(h, lat_ax), dot(h, fwd))
        roll.append(math.degrees(math.atan2(h.z, max(hl, 1e-3))))
        hyaw.append(math.degrees(math.atan2(dot(h, fwd), dot(h, lat_ax))))
        al = _w(p, 'upperarm_l').translation; ar = _w(p, 'upperarm_r').translation; c = ar - al
        cyaw.append(math.degrees(math.atan2(dot(c, fwd), dot(c, lat_ax))))
        fl.append(_w(p, 'foot_l').translation.z); fr_.append(_w(p, 'foot_r').translation.z)
    # remove linear drift of lateral (curved / non-centred loops)
    k = len(lat)
    if k > 2:
        a = (lat[-1] - lat[0]) / (k - 1); lat = [lat[i] - a * i for i in range(k)]
    hyaw = _unwrap(hyaw); cyaw = _unwrap(cyaw)
    ml = sum(hyaw) / k; mc = sum(cyaw) / k
    num = sum((hyaw[i] - ml) * (cyaw[i] - mc) for i in range(k)); den = math.sqrt(sum((x - ml) ** 2 for x in hyaw) * sum((x - mc) ** 2 for x in cyaw)) or 1
    steps = 0
    for f in (fl, fr_):
        lo = min(f)
        thr = lo + 0.25 * (max(f) - lo)
        steps += sum(1 for i in range(1, k) if f[i - 1] > thr >= f[i])
    return {'len': round(T, 3), 'frames': n, 'speed': round(dist / T, 1) if T > 0 else 0, 'lat': round(_pp(lat), 2), 'bob': round(_pp(bob), 2),
            'roll': round(_pp(roll), 2), 'hyaw': round(_pp(hyaw), 2), 'cyaw': round(_pp(cyaw), 2), 'ctr': round(num / den, 2),
            'cad': round(steps / T * 60, 1) if T > 0 else 0, 'rootmove': round((root[-1] - root[0]).length(), 1)}


def bake_legs(c, orig):
    """Re-solve both legs (two-bone, original knee plane as pole) so the FK feet land on the ORIGINAL foot transforms after the
    pelvis edit; writes thigh/calf/foot local rotations. orig = list of AnimPoses of the unedited clip (same frame count)."""
    MLb = u.MathLibrary
    n, T, ps = _poses(c)
    tracks = {}
    for side in ('l', 'r'):
        th, ca, fo = 'thigh_' + side, 'calf_' + side, 'foot_' + side
        th_l = [L.get_bone_pose_for_frame(c, th, f, False) for f in range(n + 1)]
        ca_l = [L.get_bone_pose_for_frame(c, ca, f, False) for f in range(n + 1)]
        fo_l = [L.get_bone_pose_for_frame(c, fo, f, False) for f in range(n + 1)]
        rt, rc, rf = [], [], []
        for i in range(n + 1):
            o = orig[i]; q = ps[i]
            H0 = _w(o, th).translation; K0 = _w(o, ca).translation; F0 = _w(o, fo)
            a = (K0 - H0).length(); b = (F0.translation - K0).length()
            H = _w(q, th).translation; Tt = F0.translation
            dv = Tt - H; d = min(max(dv.length(), 1e-3), a + b - 0.05); uu = dv * (1.0 / max(dv.length(), 1e-3))
            pv = K0 - H0; pv = pv - uu * (pv.x * uu.x + pv.y * uu.y + pv.z * uu.z); pv = pv * (1.0 / max(pv.length(), 1e-4))
            x = (a * a - b * b + d * d) / (2 * d); h = math.sqrt(max(a * a - x * x, 0.0))
            K = H + uu * x + pv * h; Fp = H + uu * d
            qth_w = MLb.quat_find_between_vectors(K0 - H0, K - H) * _w(o, th).rotation
            qca_w = MLb.quat_find_between_vectors(F0.translation - K0, Fp - K) * _w(o, ca).rotation
            qpel_w = _w(q, 'pelvis').rotation
            lth = qpel_w.inversed() * qth_w; lth.normalize()
            lca = qth_w.inversed() * qca_w; lca.normalize()
            lfo = qca_w.inversed() * F0.rotation; lfo.normalize()
            rt.append(lth); rc.append(lca); rf.append(lfo)
        tracks[th] = (th_l, rt); tracks[ca] = (ca_l, rc); tracks[fo] = (fo_l, rf)
    ctl = c.get_editor_property('controller')
    for b, (loc, rots) in tracks.items():
        ctl.set_bone_track_keys(b, [x.translation for x in loc], rots, [x.scale3d for x in loc])

def make_variant(src_path, dst_folder, dst_name, k_lat=0.6, k_rot=0.6, bake=True):
    """Duplicate src into dst and scale the pelvis lateral/roll/yaw oscillation by k around the mean. Returns the new asset."""
    dst = dst_folder.rstrip('/') + '/' + dst_name
    if u.EditorAssetLibrary.does_asset_exist(dst): u.EditorAssetLibrary.delete_asset(dst)
    c = u.EditorAssetLibrary.duplicate_asset(src_path, dst)
    n, T, ps = _poses(c)
    m0 = measure(c)
    pel_l = [L.get_bone_pose_for_frame(c, 'pelvis', f, False) for f in range(n + 1)]
    sp1_l = [L.get_bone_pose_for_frame(c, 'spine_01', f, False) for f in range(n + 1)]
    # original feet relative to ik_foot_root, baked to ik_foot (component space)
    feet = {'ik_foot_l': [], 'ik_foot_r': []}
    for p in ps:
        R = _w(p, 'ik_foot_root')
        for ik, fb in (('ik_foot_l', 'foot_l'), ('ik_foot_r', 'foot_r')):
            feet[ik].append(u.MathLibrary.compose_transforms(_w(p, fb), u.MathLibrary.invert_transform(R)))
    # pelvis local translation is in root space (pelvis parent = root): oscillation around the mean, lateral axis from the travel
    d = _w(ps[-1], 'pelvis').translation - _w(ps[0], 'pelvis').translation
    dist = math.hypot(d.x, d.y); fwd = (d.x / dist, d.y / dist) if dist > 5 else (0.0, 1.0); lat = (fwd[1], -fwd[0])
    lx = [p.translation.x * lat[0] + p.translation.y * lat[1] for p in pel_l]
    kk = len(lx); a = (lx[-1] - lx[0]) / max(kk - 1, 1); ml = sum(lx[i] - a * i for i in range(kk)) / kk
    # mean pelvis rotation (component): average quaternion by normalised sum (small oscillation)
    qs = [p.rotation for p in pel_l]; qm = u.Quat(sum(q.x for q in qs), sum(q.y for q in qs), sum(q.z for q in qs), sum(q.w for q in qs)); qm.normalize()
    new_t = []; new_r = []; sp_r = []
    for i, p in enumerate(pel_l):
        off = (lx[i] - a * i - ml) * (k_lat - 1.0)
        t = p.translation; new_t.append(u.Vector(t.x + off * lat[0], t.y + off * lat[1], t.z))
        q = p.rotation
        if q.x * qm.x + q.y * qm.y + q.z * qm.z + q.w * qm.w < 0: q = u.Quat(-q.x, -q.y, -q.z, -q.w)
        qn = u.MathLibrary.quat_slerp(qm, q, k_rot); qn.normalize(); new_r.append(qn)
        # spine_01 world rot = pelvis * spine_01_local -> keep it: s' = pelvis'^-1 * pelvis * s
        keep = qn.inversed() * q
        s = keep * sp1_l[i].rotation; s.normalize(); sp_r.append(s)
    ctl = c.get_editor_property('controller')
    ctl.set_bone_track_keys('pelvis', new_t, new_r, [p.scale3d for p in pel_l])
    ctl.set_bone_track_keys('spine_01', [p.translation for p in sp1_l], sp_r, [p.scale3d for p in sp1_l])
    for ik, tr in feet.items():
        ctl.set_bone_track_keys(ik, [x.translation for x in tr], [x.rotation for x in tr], [u.Vector(1, 1, 1) for _ in tr])
    if bake: bake_legs(c, ps)
    m1 = measure(c)
    return c, m0, m1

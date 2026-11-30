# rt_pack.py (2026-11-30 asset intake): UE5-Manny-skeleton pack clips -> driver UEFN skeleton project copies.
# Same proven recipe as Tools/UE59_20261129/w_unarmed19.py: RTG_UE5_to_UEFN batch retarget, source root motion restored and
# scaled by the pelvis travel ratio, ik_foot_l/r baked = foot (driver ABP runs LegIK to ik_foot). Vendor sources untouched.
# Use from an editor Python call: exec(open(this).read()); res = retarget(paths, src_mesh, dst_folder, prefix)  (in memory, NOT saved;
# save the returned package list with Tools/ClaudeUnreal_20261105/gsave_new.sh).
import unreal as u
RTG = '/Game/AAMS/Demo/Characters/Mannequins/Rigs/RTG_UE5_to_UEFN'
TGT_MESH = '/Game/Characters/UEFN_Mannequin/Meshes/SKM_UEFN_Mannequin'
L = u.AnimationLibrary; AP = u.AnimPoseExtensions
_O = u.AnimPoseEvaluationOptions(); _O.set_editor_property('evaluation_type', u.AnimDataEvalType.RAW)

def _fix(s, c):
    nf = L.get_num_frames(c); nfs = L.get_num_frames(s)
    rs = [L.get_bone_pose_for_frame(s, 'root', min(f, nfs), False) for f in range(nf + 1)]
    ps = [L.get_bone_pose_for_frame(s, 'pelvis', f, False) for f in (0, nfs)]
    pc = [L.get_bone_pose_for_frame(c, 'pelvis', f, False) for f in range(nf + 1)]
    comp = lambda rt, pl: u.Vector(rt.translation.x + pl.translation.x, rt.translation.y + pl.translation.y, rt.translation.z + pl.translation.z)
    srcd = (comp(rs[-1], ps[1]) - comp(rs[0], ps[0])).length(); cpd = (pc[-1].translation - pc[0].translation).length()
    rootmove = (rs[-1].translation - rs[0].translation).length(); k = 1.0
    if rootmove > 1.0:
        k = cpd / srcd if srcd > 1 else 1.0
        root = [u.Vector(r.translation.x * k, r.translation.y * k, r.translation.z * k) for r in rs]
        ctl = c.get_editor_property('controller')
        ctl.set_bone_track_keys('root', root, [r.rotation for r in rs], [u.Vector(1, 1, 1) for _ in root])
        ctl.set_bone_track_keys('pelvis', [p.translation - r for p, r in zip(pc, root)], [p.rotation for p in pc], [p.scale3d for p in pc])
        c.set_editor_property('enable_root_motion', True)
    fr = c.get_play_length() / max(nf, 1); tk = {'ik_foot_l': ([], []), 'ik_foot_r': ([], [])}
    for f in range(nf + 1):
        pose = AP.get_anim_pose_at_time(c, min(f * fr, c.get_play_length()), _O)
        R = AP.get_bone_pose(pose, 'ik_foot_root', u.AnimPoseSpaces.WORLD)
        for ik, fb in (('ik_foot_l', 'foot_l'), ('ik_foot_r', 'foot_r')):
            F = AP.get_bone_pose(pose, fb, u.AnimPoseSpaces.WORLD); loc = u.MathLibrary.compose_transforms(F, u.MathLibrary.invert_transform(R))
            tk[ik][0].append(loc.translation); tk[ik][1].append(loc.rotation)
    ctl = c.get_editor_property('controller')
    for ik, (pp, rr) in tk.items(): ctl.set_bone_track_keys(ik, pp, rr, [u.Vector(1, 1, 1) for _ in pp])
    return rootmove, k

def retarget(paths, src_mesh, dst_folder, prefix, strip=''):
    ar = u.AssetRegistryHelpers.get_asset_registry()
    ads = []
    for p in paths:
        ad = ar.get_asset_by_object_path(p + '.' + p.split('/')[-1])
        if ad.is_valid(): ads.append(ad)
    out = u.IKRetargetBatchOperation.duplicate_and_retarget(ads, u.load_asset(src_mesh), u.load_asset(TGT_MESH), u.load_asset(RTG),
                                                           strip, '', prefix, '', dst_folder, False, False, False)
    res = []
    for ad in ads:
        n = str(ad.asset_name); s = u.load_asset(str(ad.package_name))
        dst = dst_folder.rstrip('/') + '/' + prefix + (n.replace(strip, '') if strip else n)
        c = u.load_asset(dst)
        if not c: res.append((n, None, 'MISSING')); continue
        rm, k = _fix(s, c)
        res.append((n, dst, 'len %.2f rootmove %.0f k %.3f' % (c.get_play_length(), rm, k)))
    return res

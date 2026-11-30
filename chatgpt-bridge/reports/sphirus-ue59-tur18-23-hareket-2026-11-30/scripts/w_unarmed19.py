# w_unarmed19.py (write, gated, --new): round 19 2026-11-29 user: 'bu paketteki her hareketi karaktere geçir, yüzme ...'. Same recipe as w_unarmed16 for the remaining sets. Original header (2026-11-28) user: "unarmed locomotion'dan tırmanma vs gibi karakterimize ekstra tepki ve özellikler
# ekleyecek animasyonları al". MandB Unarmed Locomotion Pack V02 (copied from the launcher vault cache to /Game/LocomotionPackV02, UE5
# Manny skeleton) -> driver UEFN skeleton copies /Game/Sphirus/Player/Anim/Unarmed/SphU_* for the hang (jump to a high ledge, hang, shimmy,
# push-up climb, lower down from a top), fall (falling, jog / sprint after a fall), crawl and ladder sets. Same recipe as w_freehang15:
# RTG_UE5_to_UEFN batch retarget, root motion restored from the source root (scaled by the pelvis travel ratio), ik_foot baked = foot
# (the driver ABP runs LegIK to ik_foot after the montage slot). Sources untouched.
import unreal as u
assert not u.get_editor_subsystem(u.UnrealEditorSubsystem).get_game_world(), 'PIE running'
A = '/Game/LocomotionPackV02/Animations/'; DST = '/Game/Sphirus/Player/Anim/Unarmed/'
SETS = ('in_water', 'jump', 'crouch', 'walk', 'jog', 'sprint', 'turn_inplace')
ar = u.AssetRegistryHelpers.get_asset_registry()
src = []
for s in SETS:
    for ad in ar.get_assets_by_path(A + s, False):
        if str(ad.asset_class_path.asset_name) == 'AnimSequence': src.append(ad)
print('UN19 sources', len(src))
out = u.IKRetargetBatchOperation.duplicate_and_retarget(src, u.load_asset('/Game/LocomotionPackV02/Demo/Characters/Mannequins/Meshes/SKM_Manny_Simple'),
    u.load_asset('/Game/Characters/UEFN_Mannequin/Meshes/SKM_UEFN_Mannequin'), u.load_asset('/Game/AAMS/Demo/Characters/Mannequins/Rigs/RTG_UE5_to_UEFN'),
    'anim_unarmed_', '', 'SphU_', '', DST, False, False, False)
print('UN19 out', len(out))
L = u.AnimationLibrary; AP = u.AnimPoseExtensions
o = u.AnimPoseEvaluationOptions(); o.set_editor_property('evaluation_type', u.AnimDataEvalType.RAW)
for ad in src:
    n = str(ad.asset_name); s = u.load_asset(str(ad.package_name)); c = u.load_asset(DST + 'SphU_' + n.replace('anim_unarmed_', ''))
    if not c: print('UN19 MISSING', n); continue
    nf = L.get_num_frames(c); nfs = L.get_num_frames(s)
    rs = [L.get_bone_pose_for_frame(s, 'root', min(f, nfs), False) for f in range(nf + 1)]
    ps = [L.get_bone_pose_for_frame(s, 'pelvis', min(f, nfs), False) for f in (0, nfs)]; pc = [L.get_bone_pose_for_frame(c, 'pelvis', f, False) for f in range(nf + 1)]
    def comp(rt, pl): return u.Vector(rt.translation.x + pl.translation.x, rt.translation.y + pl.translation.y, rt.translation.z + pl.translation.z)
    srcd = (comp(rs[-1], ps[1]) - comp(rs[0], ps[0])).length(); cpd = (pc[-1].translation - pc[0].translation).length()
    rootmove = (rs[-1].translation - rs[0].translation).length()
    if rootmove > 1.0:
        k = cpd / srcd if srcd > 1 else 1.0
        root = [u.Vector(r.translation.x * k, r.translation.y * k, r.translation.z * k) for r in rs]
        ctl = c.get_editor_property('controller')
        ctl.set_bone_track_keys('root', root, [r.rotation for r in rs], [u.Vector(1, 1, 1) for _ in root])
        ctl.set_bone_track_keys('pelvis', [p.translation - r for p, r in zip(pc, root)], [p.rotation for p in pc], [p.scale3d for p in pc])
        c.set_editor_property('enable_root_motion', True)
    else:
        k = 1.0
    fr = c.get_play_length() / max(nf, 1); tk = {'ik_foot_l': ([], []), 'ik_foot_r': ([], [])}
    for f in range(nf + 1):
        pose = AP.get_anim_pose_at_time(c, min(f * fr, c.get_play_length()), o)
        R = AP.get_bone_pose(pose, 'ik_foot_root', u.AnimPoseSpaces.WORLD)
        for ik, fb in (('ik_foot_l', 'foot_l'), ('ik_foot_r', 'foot_r')):
            F = AP.get_bone_pose(pose, fb, u.AnimPoseSpaces.WORLD); loc = u.MathLibrary.compose_transforms(F, u.MathLibrary.invert_transform(R))
            tk[ik][0].append(loc.translation); tk[ik][1].append(loc.rotation)
    ctl = c.get_editor_property('controller')
    for ik, (pp, rr) in tk.items(): ctl.set_bone_track_keys(ik, pp, rr, [u.Vector(1, 1, 1) for _ in pp])
    e = L.get_bone_pose_for_frame(c, 'root', nf, False).translation
    print('UN19', n, 'len %.2f' % c.get_play_length(), 'rootmove %.0f k %.3f' % (rootmove, k), 'root end (%.0f,%.0f,%.0f)' % (e.x, e.y, e.z), 'saved', u.EditorAssetLibrary.save_loaded_asset(c, False))

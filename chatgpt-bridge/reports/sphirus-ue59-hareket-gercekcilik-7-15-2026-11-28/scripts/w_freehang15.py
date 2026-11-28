# w_freehang15.py (write, gated): 2026-11-28 (user photos: hanging on the wall the hands float, the feet cross into each other, the knees
# go into the wall). The AAMS braced hang itself is a frog pose (knees spread to the wall, feet together; the retarget closed the feet to 0 cm)
# -> the hang becomes a free hang: SphL_ copies of AAMS FreeHang Idle / DropToHang / FallToFreeHangIdle / MoveLeft / MoveRight (legs hang,
# arms long, matches the existing FreeHang_Mantle leg-hook climb), retargeted like w_ledge_rtg13 (root motion restored) + ik_foot baked like
# w_ikfoot13. Sources untouched.
import unreal as u
assert not u.get_editor_subsystem(u.UnrealEditorSubsystem).get_game_world(), 'PIE running'
A = '/Game/AAMS/AAMS/Animations/'; DST = '/Game/Sphirus/Player/Anim/Ledge/'
CL = {n: 'Ledge/FreeHang/' for n in ('AS_Ledge_FreeHang_Idle', 'AS_Ledge_FreeHang_DropToHang', 'AS_Ledge_FreeHang_FallToFreeHangIdle', 'AS_Ledge_FreeHang_MoveLeft', 'AS_Ledge_FreeHang_MoveRight')}
src = [u.EditorAssetLibrary.find_asset_data(A + s + n) for n, s in CL.items()]
out = u.IKRetargetBatchOperation.duplicate_and_retarget(src, u.load_asset('/Game/AAMS/Demo/Characters/Mannequins/Meshes/SKM_Manny_Simple'), u.load_asset('/Game/Characters/UEFN_Mannequin/Meshes/SKM_UEFN_Mannequin'),
    u.load_asset('/Game/AAMS/Demo/Characters/Mannequins/Rigs/RTG_UE5_to_UEFN'), '', '', 'SphL_', '', DST, False, False, False)
print('FH15 out', [str(a.asset_name) for a in out])
L = u.AnimationLibrary
for n, sub in CL.items():
    s = u.load_asset(A + sub + n); c = u.load_asset(DST + 'SphL_' + n); nf = L.get_num_frames(c); nfs = L.get_num_frames(s)
    rs = [L.get_bone_pose_for_frame(s, 'root', min(f, nfs), False) for f in range(nf + 1)]
    ps = [L.get_bone_pose_for_frame(s, 'pelvis', min(f, nfs), False) for f in (0, nfs)]; pc = [L.get_bone_pose_for_frame(c, 'pelvis', f, False) for f in range(nf + 1)]
    def comp(rt, pl): return u.Vector(rt.translation.x + pl.translation.x, rt.translation.y + pl.translation.y, rt.translation.z + pl.translation.z)
    srcd = (comp(rs[-1], ps[1]) - comp(rs[0], ps[0])).length(); cpd = (pc[-1].translation - pc[0].translation).length(); k = cpd / srcd if srcd > 1 else 1.0
    root = [u.Vector(r.translation.x * k, r.translation.y * k, r.translation.z * k) for r in rs]
    ctl = c.get_editor_property('controller')
    ctl.set_bone_track_keys('root', root, [u.Quat() for _ in root], [u.Vector(1, 1, 1) for _ in root])
    ctl.set_bone_track_keys('pelvis', [p.translation - r for p, r in zip(pc, root)], [p.rotation for p in pc], [p.scale3d for p in pc])
    c.set_editor_property('enable_root_motion', True)
    e = L.get_bone_pose_for_frame(c, 'root', nf, False).translation
    print('FH15', n, 'skel', c.get_editor_property('skeleton').get_name(), 'frames', nf, 'k %.3f' % k, 'root end (%.0f,%.0f,%.0f)' % (e.x, e.y, e.z), 'saved', u.EditorAssetLibrary.save_loaded_asset(c, False))

D = '/Game/Sphirus/Player/Anim/Ledge/'; L = u.AnimationLibrary; AP = u.AnimPoseExtensions
o = u.AnimPoseEvaluationOptions(); o.set_editor_property('evaluation_type', u.AnimDataEvalType.RAW)
names = ['SphL_' + n for n in CL]
for n in names:
    a = u.load_asset(D + n)
    if not isinstance(a, u.AnimSequence): continue
    nf = L.get_num_frames(a); fr = a.get_play_length() / max(nf, 1); tk = {'ik_foot_l': ([], []), 'ik_foot_r': ([], [])}
    for f in range(nf + 1):
        ps = AP.get_anim_pose_at_time(a, min(f * fr, a.get_play_length()), o)
        R = AP.get_bone_pose(ps, 'ik_foot_root', u.AnimPoseSpaces.WORLD)
        for ik, fb in (('ik_foot_l', 'foot_l'), ('ik_foot_r', 'foot_r')):
            F = AP.get_bone_pose(ps, fb, u.AnimPoseSpaces.WORLD); loc = R.inverse().multiply(F) if hasattr(R, 'multiply') else F.multiply(R.inverse())
            loc = F * R.inverse() if False else u.MathLibrary.compose_transforms(F, u.MathLibrary.invert_transform(R))
            tk[ik][0].append(loc.translation); tk[ik][1].append(loc.rotation)
    ctl = a.get_editor_property('controller')
    for ik, (pp, rr) in tk.items(): ctl.set_bone_track_keys(ik, pp, rr, [u.Vector(1, 1, 1) for _ in pp])
    chk = AP.get_bone_pose(AP.get_anim_pose_at_time(a, a.get_play_length() * 0.5, o), 'ik_foot_r', u.AnimPoseSpaces.WORLD).translation
    ft = AP.get_bone_pose(AP.get_anim_pose_at_time(a, a.get_play_length() * 0.5, o), 'foot_r', u.AnimPoseSpaces.WORLD).translation
    print('FH15IK', n, 'frames', nf, 'mid ik_foot_r (%.0f,%.0f,%.0f) foot_r (%.0f,%.0f,%.0f)' % (chk.x, chk.y, chk.z, ft.x, ft.y, ft.z), 'saved', u.EditorAssetLibrary.save_loaded_asset(a, False))
    fl = AP.get_bone_pose(AP.get_anim_pose_at_time(a, 0.0, o), 'foot_l', u.AnimPoseSpaces.WORLD).translation; fr_ = AP.get_bone_pose(AP.get_anim_pose_at_time(a, 0.0, o), 'foot_r', u.AnimPoseSpaces.WORLD).translation
    hl = AP.get_bone_pose(AP.get_anim_pose_at_time(a, 0.0, o), 'hand_l', u.AnimPoseSpaces.WORLD).translation; pv = AP.get_bone_pose(AP.get_anim_pose_at_time(a, 0.0, o), 'pelvis', u.AnimPoseSpaces.WORLD).translation
    print('FH15POSE', n, 'len %.2f' % a.get_play_length(), 'foot_l (%.0f,%.0f,%.0f) foot_r (%.0f,%.0f,%.0f) hand_l (%.0f,%.0f,%.0f) pelvis (%.0f,%.0f,%.0f)' % (fl.x, fl.y, fl.z, fr_.x, fr_.y, fr_.z, hl.x, hl.y, hl.z, pv.x, pv.y, pv.z))

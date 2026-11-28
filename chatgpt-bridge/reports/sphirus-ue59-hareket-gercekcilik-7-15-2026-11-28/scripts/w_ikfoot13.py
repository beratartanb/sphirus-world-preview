# w_ikfoot13.py (write, gated): ik_foot_l / ik_foot_r tracks for the retargeted ledge / climb copies (SphL_*). The driver ABP (GASP) runs
# FootPlacement + LegIK after the DefaultSlot; LegIK pulls foot_l/r to ik_foot_l/r, which the batch retarget left static at the root -> both
# feet sat side by side at one height through every SphL montage (the leg-over step and the braced feet on the wall never showed).
# Per frame: ik_foot_root keeps its own track; ik_foot_x local = inverse(ik_foot_root component) * foot_x component (rotation + translation).
import unreal as u
assert not u.get_editor_subsystem(u.UnrealEditorSubsystem).get_game_world(), 'PIE running'
D = '/Game/Sphirus/Player/Anim/Ledge/'; L = u.AnimationLibrary; AP = u.AnimPoseExtensions
o = u.AnimPoseEvaluationOptions(); o.set_editor_property('evaluation_type', u.AnimDataEvalType.RAW)
names = [p.split('.')[0].split('/')[-1] for p in u.EditorAssetLibrary.list_assets(D, False) if p.split('/')[-1].startswith('SphL_')]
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
    print('IKF13', n, 'frames', nf, 'mid ik_foot_r (%.0f,%.0f,%.0f) foot_r (%.0f,%.0f,%.0f)' % (chk.x, chk.y, chk.z, ft.x, ft.y, ft.z), 'saved', u.EditorAssetLibrary.save_loaded_asset(a, False))

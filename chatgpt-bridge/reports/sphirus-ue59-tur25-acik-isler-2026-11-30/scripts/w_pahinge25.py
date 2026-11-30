# w_pahinge25.py (write, gated): ragdoll reverse knee / elbow (drop400 / trip: kneeRev 16-25 %, elbRev 16-37 %). Vendor PA_UEFN_Mannequin
# knee (calf) and elbow (lowerarm) hinges are twist +-60 deg SYMMETRIC around the reference pose = 60 deg backwards allowed.
# Project copy PA_Sph_UEFN_Mannequin (vendor untouched): twist limit HINGE_LIM, AngularRotationOffset roll = HINGE_SIGN x HINGE_LIM so the
# range becomes 0 .. 2 x HINGE_LIM one way; assigned as the driver Mesh physics_asset_override on BP_HybridA_Player.
import unreal as u, builtins
assert not u.get_editor_subsystem(u.UnrealEditorSubsystem).get_game_world(), 'PIE running'
SIGN = float(getattr(builtins, 'HINGE_SIGN', 1.0)); LIM = float(getattr(builtins, 'HINGE_LIM', 70.0))
SRC = '/Game/Characters/UEFN_Mannequin/Rigs/PA_UEFN_Mannequin'; DST = '/Game/Sphirus/Player/GASP/Rig/PA_Sph_UEFN_Mannequin'
EA = u.EditorAssetLibrary
if not EA.does_asset_exist(DST): assert EA.duplicate_asset(SRC, DST)
pa = u.load_asset(DST); n = 0
for i in range(0, 200):
    o = u.find_object(None, DST + '.PA_Sph_UEFN_Mannequin:PhysicsConstraintTemplate_%d' % i)
    if not o: continue
    ci = o.get_editor_property('DefaultInstance'); b1 = str(ci.get_editor_property('constraint_bone1'))
    if b1 not in ('calf_l', 'calf_r', 'lowerarm_l', 'lowerarm_r'): continue
    pr = ci.get_editor_property('profile_instance'); tl = pr.get_editor_property('twist_limit'); tl.set_editor_property('twist_limit_degrees', LIM); pr.set_editor_property('twist_limit', tl)
    ci.set_editor_property('profile_instance', pr); ci.set_editor_property('angular_rotation_offset', u.Rotator(roll=SIGN * LIM, pitch=0.0, yaw=0.0))
    o.set_editor_property('DefaultInstance', ci); n += 1
    chk = o.get_editor_property('DefaultInstance'); print('HINGE25', b1, chk.get_editor_property('angular_rotation_offset'), chk.get_editor_property('profile_instance').get_editor_property('twist_limit').get_editor_property('twist_limit_degrees'))
assert n == 4, n
assert EA.save_loaded_asset(pa, False)
bp = u.load_asset('/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player'); cdo = u.get_default_object(bp.generated_class())
cdo.get_editor_property('mesh').set_editor_property('physics_asset_override', pa)
print('HINGE25 override', cdo.get_editor_property('mesh').get_editor_property('physics_asset_override').get_path_name())
assert EA.save_loaded_asset(bp, False); print('HINGE25 saved sign', SIGN, 'lim', LIM)

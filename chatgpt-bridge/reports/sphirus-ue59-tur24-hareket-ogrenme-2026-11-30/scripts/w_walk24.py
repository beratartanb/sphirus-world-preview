# w_walk24.py (write, gated): round 24 walk root causes.
#  1 SphU_walk_fwd_loop was flagged NON-looping (PoseSearchLibrary.is_animation_asset_looping False; M_Neutral_Walk_Loop_F True): Pose
#    Search excludes the last 0.3 s of a non-looping clip and pads its trajectory past the end, so the 1.03 s loop never matched a steady
#    walk query (d2023* walks: landing / run-to-walk / Neutral clips only). Loop flag on.
#  2 Walk speed 150 with WalkSpeeds 128: AC_Sph_Motion writes CharacterMovement.MinAnalogWalkSpeed = min(RcAnalogMin 150, TurnCap) every
#    tick (hk_cmc24: min_analog 150 > max_walk 128 -> analog floor wins). RcAnalogMin 150 -> 120 (below every walk speed) on the
#    AC_Sph_Motion CDO and the SphMotion templates.
import unreal as u
assert not u.get_editor_subsystem(u.UnrealEditorSubsystem).get_game_world(), 'PIE running'
EA = u.EditorAssetLibrary
a = u.load_asset('/Game/Sphirus/Player/Anim/Unarmed/SphU_walk_fwd_loop')
for k in ('loop', 'b_loop'):
    try: a.set_editor_property(k, True); print('WALK24 loop prop', k); break
    except Exception as e: print('WALK24 no', k, str(e)[:80])
print('WALK24 looping now', u.PoseSearchLibrary.is_animation_asset_looping(a))
objs = [u.get_default_object(u.load_asset('/Game/Sphirus/Player/Motion/AC_Sph_Motion').generated_class())]
sds = u.get_engine_subsystem(u.SubobjectDataSubsystem)
for bp in ('/Game/Sphirus/Player/GASP/BP_Sph_GASPCharacter', '/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player'):
    for h in sds.k2_gather_subobject_data_for_blueprint(u.load_asset(bp)):
        o = u.SubobjectDataBlueprintFunctionLibrary.get_object(u.SubobjectDataBlueprintFunctionLibrary.get_data(h))
        if o and 'SphMotion' in o.get_name(): objs.append(o)
for o in objs:
    print('WALK24 rc before', o.get_path_name()[-80:], o.get_editor_property('RcAnalogMin')); o.set_editor_property('RcAnalogMin', 120.0)
assert EA.save_loaded_asset(a, False)
for p in ('/Game/Sphirus/Player/Motion/AC_Sph_Motion', '/Game/Sphirus/Player/GASP/BP_Sph_GASPCharacter', '/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player'):
    print('WALK24 save', p.split('/')[-1], EA.save_loaded_asset(u.load_asset(p), False))

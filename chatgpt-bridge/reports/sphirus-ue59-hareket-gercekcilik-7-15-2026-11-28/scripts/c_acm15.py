# c_acm15.py (in-memory; saved by w_save13): gait-up acceleration (2026-11-28 user: walk / tempo -> run transition too abrupt). The straight
# gait-up scale AC_Sph_Motion.GaitUpAcc 0.38 -> 0.30 (walk -> jog 180 -> 415 cm/s took ~0.9 s) on the CDO + SphMotion templates.
import unreal as u
VALS = {'GaitUpAcc': 0.30}
bp = u.load_asset('/Game/Sphirus/Player/Motion/AC_Sph_Motion'); cdo = u.get_default_object(bp.generated_class())
for k, v in VALS.items(): cdo.set_editor_property(k, v)
scs = u.get_engine_subsystem(u.SubobjectDataSubsystem); SD = u.SubobjectDataBlueprintFunctionLibrary; n = 0
for path in ('/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player', '/Game/Sphirus/Player/GASP/BP_Sph_GASPCharacter'):
    pb = u.load_asset(path)
    for h in scs.k2_gather_subobject_data_for_blueprint(pb):
        d = SD.get_data(h); o = SD.get_object(d)
        if o and o.get_class().get_name().startswith('AC_Sph_Motion'):
            for k, v in VALS.items(): o.set_editor_property(k, v)
            n += 1
print('ACM15', VALS, 'templates', n, cdo.get_editor_property('GaitUpAcc'))

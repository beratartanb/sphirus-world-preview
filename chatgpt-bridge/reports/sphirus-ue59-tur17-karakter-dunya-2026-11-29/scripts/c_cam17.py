# c_cam17.py (in-memory; saved by w_save17): round 17 Black Eye camera defaults on the AC_Sph_Camera CDO + BP_HybridA_Player SphCamera
# template. Measured 2026-11-29 (f17_camF / f17_bob8): mask inspection handheld-mild sway 1.0 deg pitch / 0.5 yaw range at 0.15;
# resonance 1 s handheld burst 0.4 deg at 0.5 x intensity, ends with the pulse; step bob outdoors walk 1.6 / jog 2.2 / sprint 1.5 cm p-p
# at SB_K 0.35 (0.3 chosen), interior x0.35, off at idle / stations / ignored look / ReduceMotion.
import unreal as u
V17 = {'BE_InspShake': 0.15, 'BE_ResShake': 0.5, 'SB_K': 0.3, 'SB_In': 0.35, 'SB_Out': 1.0, 'SB_Spr': 0.6}
bp17 = u.load_asset('/Game/Sphirus/Player/Camera/AC_Sph_Camera'); cdo17 = u.get_default_object(bp17.generated_class())
for k, v in V17.items(): cdo17.set_editor_property(k, v)
pb17 = u.load_asset('/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player'); scs17 = u.get_engine_subsystem(u.SubobjectDataSubsystem); SD17 = u.SubobjectDataBlueprintFunctionLibrary; n17 = 0
for h in scs17.k2_gather_subobject_data_for_blueprint(pb17):
    d = SD17.get_data(h); o = SD17.get_object(d)
    if o and str(SD17.get_variable_name(d)) == 'SphCamera':
        for k, v in V17.items(): o.set_editor_property(k, v)
        n17 += 1
print('CAM17', V17, 'templates', n17, {k: cdo17.get_editor_property(k) for k in V17})

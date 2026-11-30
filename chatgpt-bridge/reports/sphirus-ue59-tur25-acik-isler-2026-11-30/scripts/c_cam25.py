# c_cam25.py (round 25, from c_cam18 pattern): climb / hang framing defaults (m_cam25) on the AC_Sph_Camera CDO + the SphCamera template.
# builtins.CAM25 overrides. CL_D arm +cm, CL_Z socket height +cm, CL_K ease rate.
import unreal as u, builtins
import unreal as u
V17 = {'CL_D': 70.0, 'CL_Z': 40.0, 'CL_K': 3.0}; V17.update(getattr(builtins, 'CAM25', None) or {})
bp17 = u.load_asset('/Game/Sphirus/Player/Camera/AC_Sph_Camera'); cdo17 = u.get_default_object(bp17.generated_class())
for k, v in V17.items(): cdo17.set_editor_property(k, v)
pb17 = u.load_asset('/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player'); scs17 = u.get_engine_subsystem(u.SubobjectDataSubsystem); SD17 = u.SubobjectDataBlueprintFunctionLibrary; n17 = 0
for h in scs17.k2_gather_subobject_data_for_blueprint(pb17):
    d = SD17.get_data(h); o = SD17.get_object(d)
    if o and str(SD17.get_variable_name(d)) == 'SphCamera':
        for k, v in V17.items(): o.set_editor_property(k, v)
        n17 += 1
print('CAM25', V17, 'templates', n17, {k: cdo17.get_editor_property(k) for k in V17})

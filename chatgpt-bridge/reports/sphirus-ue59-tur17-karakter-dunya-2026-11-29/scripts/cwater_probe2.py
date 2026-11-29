import unreal as u
def dump(p):
    m = u.load_asset(p); print('CW2', p, m.get_class().get_name(), 'parent', m.get_editor_property('parent').get_path_name() if hasattr(m, 'get_editor_property') and isinstance(m, u.MaterialInstance) else '')
    if isinstance(m, u.MaterialInstance):
        for x in m.get_editor_property('scalar_parameter_values'): print('CW2   s', x.parameter_info.name, round(x.parameter_value, 4))
        for x in m.get_editor_property('vector_parameter_values'): print('CW2   v', x.parameter_info.name, x.parameter_value)
        for x in m.get_editor_property('texture_parameter_values'): print('CW2   t', x.parameter_info.name, x.parameter_value.get_name() if x.parameter_value else None)
dump('/Game/Sphirus/World/Chapter01/Materials/MI_C01_Lake'); dump('/Game/GraceRanger/Environment/Exterior20260921/Materials/MI_EX_Pond')
M = u.load_asset('/Game/Calysto/World/Material/Water/M_Lake')
for n in u.MaterialEditingLibrary.get_scalar_parameter_names(M): print('CW2 Mlake s', n, u.MaterialEditingLibrary.get_material_default_scalar_parameter_value(M, n))
for n in u.MaterialEditingLibrary.get_vector_parameter_names(M): print('CW2 Mlake v', n, u.MaterialEditingLibrary.get_material_default_vector_parameter_value(M, n))
print('CW2 C01 refs', u.EditorAssetLibrary.find_package_referencers_for_asset('/Game/Sphirus/World/Chapter01/Materials/MI_C01_Lake', False))
b = u.load_asset('/Game/Calysto/World/Blueprint/Utility/BP_LakeSpline'); print('CW2 lakespline', b.generated_class(), [c.get_name() for c in []])

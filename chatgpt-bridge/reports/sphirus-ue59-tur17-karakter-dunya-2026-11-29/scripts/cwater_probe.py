# cwater_probe.py (read-only): Calysto lake/water materials + current pond surface + Water plugin state.
import unreal as u, json
out = {}
for p in ('/Game/Calysto/World/Material/Water/M_Lake', '/Game/Calysto/World/Material/Water/MI_Lake', '/Game/Calysto/World/Material/Water/M_Water', '/Game/Calysto/World/Material/Water/MI_Water_Ocean'):
    m = u.load_asset(p); d = {'class': m.get_class().get_name()}
    base = m if isinstance(m, u.Material) else m.get_base_material()
    for k in ('shading_model', 'material_domain', 'blend_mode', 'used_with_static_lighting', 'used_with_instanced_static_meshes', 'used_with_water', 'two_sided'):
        try: d[k] = str(base.get_editor_property(k))
        except Exception as e: pass
    if isinstance(m, u.MaterialInstanceConstant):
        d['parent'] = m.get_editor_property('parent').get_path_name()
        d['scalars'] = {str(x.parameter_info.name): x.parameter_value for x in m.get_editor_property('scalar_parameter_values')}
        d['vectors'] = {str(x.parameter_info.name): str(x.parameter_value) for x in m.get_editor_property('vector_parameter_values')}
        d['textures'] = {str(x.parameter_info.name): (x.parameter_value.get_path_name() if x.parameter_value else None) for x in m.get_editor_property('texture_parameter_values')}
    else:
        d['scalar_names'] = [str(n) for n in u.MaterialEditingLibrary.get_scalar_parameter_names(m)]
        d['vector_names'] = [str(n) for n in u.MaterialEditingLibrary.get_vector_parameter_names(m)]
        d['texture_names'] = [str(n) for n in u.MaterialEditingLibrary.get_texture_parameter_names(m)]
    d['deps'] = [str(x) for x in u.EditorAssetLibrary.find_package_referencers_for_asset(p, False)][:10]
    out[p] = d
ar = u.AssetRegistryHelpers.get_asset_registry()
out['m_lake_deps'] = [str(x) for x in ar.get_dependencies('/Game/Calysto/World/Material/Water/M_Lake', u.AssetRegistryDependencyOptions())] if hasattr(ar, 'get_dependencies') else None
out['water_plugin'] = [n for n in ('WaterBodyLake', 'WaterBodyLakeComponent', 'WaterSubsystem') if hasattr(u, n)]
w = u.get_editor_subsystem(u.UnrealEditorSubsystem).get_editor_world()
for a in u.GameplayStatics.get_all_actors_of_class(w, u.Actor):
    lab = a.get_actor_label()
    if 'Pond' in lab or 'Water' in a.get_class().get_name() or 'Lake' in lab:
        e = {'class': a.get_class().get_name(), 'loc': str(a.get_actor_location()), 'scale': str(a.get_actor_scale3d()), 'level': a.get_level().get_outer().get_name()}
        for c in a.get_components_by_class(u.StaticMeshComponent):
            e['mesh'] = c.static_mesh.get_path_name() if c.static_mesh else None; e['mats'] = [m.get_path_name() if m else None for m in c.get_materials()]
            b = c.static_mesh.get_bounding_box() if c.static_mesh else None; e['bounds'] = str(b.max - b.min) if b else None
        o = a.get_actor_bounds(False); e['world_extent'] = str(o[1])
        out[lab] = e
open(u.Paths.convert_relative_path_to_full(u.Paths.project_saved_dir()) + 'UE59Work/r17/cwater_probe.json', 'w', encoding='utf8').write(json.dumps(out, indent=1, default=str))
print('CWPROBE ok', [k for k in out if not k.startswith('/')])

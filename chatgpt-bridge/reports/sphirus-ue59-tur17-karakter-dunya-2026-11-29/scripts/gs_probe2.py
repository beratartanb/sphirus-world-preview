# gs_probe2.py (read-only): simple-collision state + bounds of candidate debris meshes; editor-world components that simulate physics.
import unreal as u, json
C = ['/Game/Fishermans_Cabin/Meshes/Small_Rocks/SM_Small_Rocks_0%d' % i for i in range(1, 6)] + ['/Game/PineForestPack/Meshes/Rocks/SM_SmallStones01', '/Game/PineForestPack/Meshes/Rocks/SM_SmallStones02'] + \
    ['/Game/Fab/Wetland___River_Props_â\u0080\u0094_19_Game-Ready_Meshes/River_Pebbles_0%d/StaticMeshes/River_Pebbles_0%d' % (i, i) for i in range(1, 5)] + \
    ['/Game/PN_coniferBushes_I/Meshes/Props/%s_GroundTwig_0%d' % (s, i) for s in ('Pine', 'Spruce') for i in range(1, 5)] + ['/Game/Fishermans_Cabin/Meshes/Sticks/SM_Sticks_0%d' % i for i in range(1, 7)] + \
    ['/Game/PineForestPack/Meshes/DeadLeaves/SM_DeadLeaves0%d' % i for i in range(1, 5)] + ['/Game/Fishermans_Cabin/Meshes/Small_Particles/SM_Particles_Woodchip_0%d' % i for i in range(1, 7)] + \
    ['/Game/OakForestEnv/Meshes/ScanAssets/SM_Stones_%d' % i for i in range(1, 5)] + ['/Game/OakForestEnv/Meshes/ScanAssets/SM_Bark', '/Game/EasyBiomes/Foliage/Debris/ForestPilePine/SM_Pile_PineBark']
ar = u.AssetRegistryHelpers.get_asset_registry()
peb = [str(d.package_name) for d in ar.get_assets_by_path('/Game/Fab', True) if 'River_Pebbles' in str(d.package_name) and str(d.asset_class_path.asset_name) == 'StaticMesh']
C = [c for c in C if 'Wetland' not in c] + peb
out = {'mesh': {}, 'sim': []}
for p in C:
    m = u.load_asset(p)
    if not m: out['mesh'][p] = 'MISSING'; continue
    bs = m.get_editor_property('body_setup'); ag = bs.get_editor_property('agg_geom') if bs else None
    n = sum(len(ag.get_editor_property(k)) for k in ('box_elems', 'sphere_elems', 'sphyl_elems', 'convex_elems')) if ag else -1
    b = m.get_bounding_box(); e = b.max - b.min
    out['mesh'][p] = {'simple': n, 'flag': str(bs.get_editor_property('collision_trace_flag')) if bs else None, 'size': [round(e.x, 1), round(e.y, 1), round(e.z, 1)], 'nanite': m.get_editor_property('nanite_settings').enabled, 'tris': m.get_num_triangles(0)}
w = u.get_editor_subsystem(u.UnrealEditorSubsystem).get_editor_world()
for a in u.GameplayStatics.get_all_actors_of_class(w, u.Actor):
    for c in a.get_components_by_class(u.PrimitiveComponent):
        try:
            if c.is_simulating_physics() or c.get_editor_property('body_instance').get_editor_property('simulate_physics'):
                out['sim'].append([a.get_actor_label(), c.get_name(), a.get_actor_location().x, a.get_actor_location().y, a.get_actor_location().z])
        except Exception: pass
open(u.Paths.convert_relative_path_to_full(u.Paths.project_saved_dir()) + 'UE59Work/r17/gs_probe2.json', 'w', encoding='utf8').write(json.dumps(out, indent=1))
print('GSPROBE2', len(out['mesh']), 'sim', len(out['sim']))

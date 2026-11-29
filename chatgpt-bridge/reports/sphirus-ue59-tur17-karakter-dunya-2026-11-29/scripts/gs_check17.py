import unreal as u, json
ss = u.get_editor_subsystem(u.GravityScatterSubsystem); w = u.get_editor_subsystem(u.UnrealEditorSubsystem).get_editor_world()
out = {'scattering': ss.is_scattering(), 'pending': ss.get_pending_object_count(), 'hism': [], 'loose': 0}
for a in u.GameplayStatics.get_all_actors_of_class(w, u.Actor):
    for c in a.get_components_by_class(u.HierarchicalInstancedStaticMeshComponent):
        m = c.static_mesh
        if m and any(k in m.get_path_name() for k in ('Small_Rocks', 'Sticks', 'GroundTwig', 'Woodchip', 'SM_Stones_3')):
            out['hism'].append([a.get_actor_label(), a.get_class().get_name(), a.get_level().get_outer().get_name(), m.get_name(), c.get_instance_count(), str(c.get_collision_enabled()), c.get_editor_property('instance_end_cull_distance')])
    if isinstance(a, u.StaticMeshActor) and a.static_mesh_component.static_mesh and any(k in a.static_mesh_component.static_mesh.get_path_name() for k in ('Small_Rocks', 'Sticks_0', 'GroundTwig', 'Woodchip')) and a.static_mesh_component.is_simulating_physics():
        out['loose'] += 1
print('GSCHECK17', json.dumps(out)[:3000])

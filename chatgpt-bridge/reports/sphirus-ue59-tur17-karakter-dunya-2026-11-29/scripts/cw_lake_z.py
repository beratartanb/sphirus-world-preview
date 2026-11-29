import unreal as u
W = u.get_editor_subsystem(u.UnrealEditorSubsystem).get_editor_world()
a = [x for x in u.GameplayStatics.get_all_actors_of_class(W, u.Actor) if x.get_actor_label() == 'EX_Pond_CalystoLake'][0]
d = a.get_components_by_class(u.DynamicMeshComponent)[0]; m = d.get_dynamic_mesh()
b = u.GeometryScript_MeshQueries.get_mesh_bounding_box(m); t = d.get_world_transform()
print('CWZ local', b.min, b.max, 'comp', t.translation, t.scale3d, 'collision', d.get_collision_enabled(), 'shadow', d.cast_shadow)

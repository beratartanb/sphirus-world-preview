import unreal as u
W = u.get_editor_subsystem(u.UnrealEditorSubsystem).get_editor_world()
for a in u.GameplayStatics.get_all_actors_of_class(W, u.Actor):
    if a.get_actor_label().startswith('GravityScatter_HISM_'):
        cs = a.get_components_by_class(u.HierarchicalInstancedStaticMeshComponent)
        print('GSL', a.get_actor_label(), a.get_name(), [(c.get_name(), c.get_instance_count()) for c in cs], str(a.get_folder_path()))

import unreal as u
w = u.get_editor_subsystem(u.UnrealEditorSubsystem).get_editor_world()
for a in u.GameplayStatics.get_all_actors_of_class(w, u.InstancedFoliageActor):
    for c in a.get_components_by_class(u.InstancedStaticMeshComponent):
        if c.get_name() == 'FoliageInstancedStaticMeshComponent_32':
            print('B32', c.static_mesh.get_path_name(), c.get_instance_count())
            for i in c.get_instances_overlapping_sphere(u.Vector(207, 2455, 80), 400.0, True):
                t = c.get_instance_transform(i, True); print('B32I', i, round(t.translation.x), round(t.translation.y), round(t.translation.z), t.rotation.rotator(), t.scale3d)

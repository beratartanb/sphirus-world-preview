import unreal as u
w = u.get_editor_subsystem(u.UnrealEditorSubsystem).get_editor_world(); P = u.Vector(207, 2455, 60)
for a in u.GameplayStatics.get_all_actors_of_class(w, u.Actor):
    for c in a.get_components_by_class(u.StaticMeshComponent):
        if isinstance(c, u.InstancedStaticMeshComponent):
            ids = c.get_instances_overlapping_sphere(P, 260.0, True)
            for i in ids[:6]:
                t = c.get_instance_transform(i, True).translation; print('NEARI', a.get_actor_label()[:40], c.static_mesh.get_name() if c.static_mesh else None, round(t.x), round(t.y), round(t.z), str(c.get_collision_enabled())[-20:])
        else:
            l = c.get_world_location()
            if (l - P).length() < 400 and c.static_mesh: print('NEAR', a.get_actor_label()[:40], c.static_mesh.get_name(), round(l.x), round(l.y), round(l.z))

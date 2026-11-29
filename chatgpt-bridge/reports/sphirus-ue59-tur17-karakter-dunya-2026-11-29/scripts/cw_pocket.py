import unreal as u, math
W = u.get_editor_subsystem(u.UnrealEditorSubsystem).get_editor_world()
a = [x for x in u.GameplayStatics.get_all_actors_of_class(W, u.Actor) if x.get_actor_label() == 'EX_Pond_CalystoLake'][0]
sp = a.get_components_by_class(u.SplineComponent)[0]; C = u.Vector(-650.0, 5050.0, -100.0)
for k, r in ((29, 2650.0),):
    ang = math.radians(k * 10.0); sp.set_location_at_spline_point(k, u.Vector(C.x + math.cos(ang) * r, C.y + math.sin(ang) * r, -100.0), u.SplineCoordinateSpace.WORLD, True)
ca = a.get_components_by_class(u.ChildActorComponent)[0].get_editor_property('child_actor'); ca.mark_for_mesh_rebuild(True)
d = a.get_components_by_class(u.DynamicMeshComponent)[0]; print('CWPOCKET', d.get_dynamic_mesh().get_triangle_count(), d.get_material(0).get_name(), d.get_editor_property('lighting_channels'))

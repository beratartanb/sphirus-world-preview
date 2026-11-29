import unreal as u
W = u.get_editor_subsystem(u.UnrealEditorSubsystem).get_editor_world()
a = [x for x in u.GameplayStatics.get_all_actors_of_class(W, u.Actor) if x.get_actor_label() == 'EX_Pond_CalystoLake'][0]
m = u.load_asset(open(u.Paths.project_saved_dir() + 'UE59Work/r17/cw_mat.txt').read().strip())
try: a.set_editor_property('Water Material', m)
except RuntimeError as e: print('CWLC2 bp-warning')
ca = a.get_components_by_class(u.ChildActorComponent)[0].get_editor_property('child_actor'); ca.mark_for_mesh_rebuild(True)
for d in a.get_components_by_class(u.DynamicMeshComponent):
    d.set_lighting_channels(False, True, False)
    d.set_material(0, m); d.set_cast_shadow(False); d.set_collision_enabled(u.CollisionEnabled.NO_COLLISION)
    print('CWLC2', d.get_material(0).get_name(), d.get_dynamic_mesh().get_triangle_count(), d.get_editor_property('lighting_channels'))

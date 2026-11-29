import unreal as u
W = u.get_editor_subsystem(u.UnrealEditorSubsystem).get_editor_world(); p = open(u.Paths.project_saved_dir() + 'UE59Work/r17/cw_mat.txt').read().strip()
a = [x for x in u.GameplayStatics.get_all_actors_of_class(W, u.Actor) if x.get_actor_label() == 'EX_Pond_CalystoLake'][0]; m = u.load_asset(p)
try: a.set_editor_property('Water Material', m)
except RuntimeError as e: print('CWSET bp-warning', str(e)[:80])
for d in a.get_components_by_class(u.DynamicMeshComponent): d.set_material(0, m); d.set_cast_shadow(False); d.set_collision_enabled(u.CollisionEnabled.NO_COLLISION)
print('CWSET', [d.get_material(0).get_name() for d in a.get_components_by_class(u.DynamicMeshComponent)], [d.get_dynamic_mesh().get_triangle_count() for d in a.get_components_by_class(u.DynamicMeshComponent)])
p0 = u.load_asset('/Game/GraceRanger/Environment/Exterior20260921/Materials/M_PR_CalystoPhysicalInland'); print('CWSET parentinfo', [str(x) for x in u.EditorAssetLibrary.find_package_referencers_for_asset('/Game/Calysto/World/Material/Water/M_Lake', False)])

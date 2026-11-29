import unreal as u
W = u.get_editor_subsystem(u.UnrealEditorSubsystem).get_editor_world()
a = [x for x in u.GameplayStatics.get_all_actors_of_class(W, u.Actor) if x.get_actor_label() == 'EX_Pond_CalystoLake'][0]
for d in a.get_components_by_class(u.DynamicMeshComponent): d.set_cast_shadow(False)
print('CWSH ok')

import unreal as u, builtins
w = u.get_editor_subsystem(u.UnrealEditorSubsystem).get_editor_world(); H = open(u.Paths.project_saved_dir() + 'UE59Work/r17/gs_hide.txt').read().strip() == '1'; n = 0
for a in u.GameplayStatics.get_all_actors_of_class(w, u.Actor):
    if a.get_actor_label().startswith('GravityScatter_HISM_'): a.set_is_temporarily_hidden_in_editor(H); n += 1
print('GSHIDE', H, n)

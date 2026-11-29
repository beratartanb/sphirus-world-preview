# gs_game_hide17.py: perf A/B only - toggles hidden-in-game on the GravityScatter_R17 HISM actors (restored to visible right after).
import unreal as u
w = u.get_editor_subsystem(u.UnrealEditorSubsystem).get_editor_world(); H = open(u.Paths.project_saved_dir() + 'UE59Work/r17/gs_hide.txt').read().strip() == '1'; n = 0
for a in u.GameplayStatics.get_all_actors_of_class(w, u.Actor):
    if a.get_actor_label().startswith('GravityScatter_HISM_'): a.set_actor_hidden_in_game(H); n += 1
print('GSGAMEHIDE', H, n)

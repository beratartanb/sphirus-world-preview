# int_exp17.py (in memory, saved via manifest): round 17 final light check - the PBL interior clamp (EV100 4..7.5) left the house interior
# almost black from the gameplay camera (r17_route_final t 2-14 s). Interior lights stay untouched (user work); only the interior
# PPV auto-exposure range is widened so the eye can adapt indoors: min EV100 from Saved/UE59Work/r17/int_exp.txt, max 6.5.
import unreal as u
W = u.get_editor_subsystem(u.UnrealEditorSubsystem).get_editor_world(); lo = float(open(u.Paths.project_saved_dir() + 'UE59Work/r17/int_exp.txt').read())
a = [x for x in u.GameplayStatics.get_all_actors_of_class(W, u.PostProcessVolume) if x.get_actor_label() == 'EX_Look_PPV_Interior'][0]
s = a.get_editor_property('settings')
print('INTEXP before', s.get_editor_property('override_auto_exposure_min_brightness'), s.get_editor_property('auto_exposure_min_brightness'), s.get_editor_property('auto_exposure_max_brightness'), s.get_editor_property('auto_exposure_bias'))
s.set_editor_property('override_auto_exposure_min_brightness', True); s.set_editor_property('override_auto_exposure_max_brightness', True)
s.set_editor_property('auto_exposure_min_brightness', lo); s.set_editor_property('auto_exposure_max_brightness', 6.5)
a.set_editor_property('settings', s); print('INTEXP after', lo, 6.5)

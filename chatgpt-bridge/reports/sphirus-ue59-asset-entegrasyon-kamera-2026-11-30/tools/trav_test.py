# trav_test.py (PIE helper, used from execute_python): spawn test boxes in the PIE world only (no editor map change) and run approach +
# jump-press scenarios. Results: montage played, max capsule z, end location relative to the box, duration, stuck/penetration flags.
import unreal as u, math
def W(): return u.get_editor_subsystem(u.UnrealEditorSubsystem).get_game_world()
def spawn_box(w, center, size):
    t = u.Transform(u.Vector(center[0], center[1], size[2] * 0.5), u.Rotator(0, 0, 0), u.Vector(size[0] / 100.0, size[1] / 100.0, size[2] / 100.0))
    a = u.GameplayStatics.begin_deferred_actor_spawn_from_class(w, u.StaticMeshActor, t)
    u.GameplayStatics.finish_spawning_actor(a, t)
    c = a.get_editor_property('static_mesh_component'); c.set_mobility(u.ComponentMobility.MOVABLE)
    c.set_static_mesh(u.load_asset('/Engine/BasicShapes/Cube')); a.set_actor_scale3d(t.scale3d); a.set_actor_location(t.translation, False, True)
    return a
LANES = {'vault90': ((20, 240, 90), 0), 'step100': ((160, 240, 100), 700), 'climb150': ((200, 240, 150), 1400), 'climb190': ((200, 240, 190), 2100), 'wall240': ((100, 240, 240), 2800)}

# lab_lights.py: light the traversal lab (z -20000, under the house terrain, so the house sun/sky do not reach it). Local rect lights facing down
# NOTE unreal.Rotator positional order is (roll, pitch, yaw).
# (grid over the zone rows) + a BOUNDED post-process volume (fixed exposure) around the lab only. Run in the open L_Sph_TraversalLab.
# Re-run safe: deletes its own folder first. LIGHT_I / LIGHT_EV override intensity (cd) / exposure.
import unreal as u
EAS = u.get_editor_subsystem(u.EditorActorSubsystem); Z0 = -20000.0; F = 'TravLab_Light'
for a in EAS.get_all_level_actors():
    if str(a.get_folder_path()) == F: EAS.destroy_actor(a)
I = globals().get('LIGHT_I', 120000.0); EB = globals().get('LIGHT_EB', -8.0)   # manual exposure bias (measured in PIE: 0 = white-out, -7 readable)
n = 0
for x in (-500.0, 3500.0, 7500.0, 11500.0):
    for y in (-7000.0, -2500.0, 2000.0, 6500.0, 11000.0):
        l = EAS.spawn_actor_from_class(u.RectLight, u.Vector(x, y, Z0 + 1600), u.Rotator(0, -90, 0)); l.set_folder_path(F); l.set_actor_label('LabLight_%d' % n); n += 1
        c = l.get_editor_property('rect_light_component')
        c.set_editor_property('intensity_units', u.LightUnits.CANDELAS); c.set_editor_property('intensity', I)
        c.set_editor_property('attenuation_radius', 6000.0); c.set_editor_property('source_width', 1200.0); c.set_editor_property('source_height', 1200.0)
        c.set_editor_property('barn_door_angle', 88.0); c.set_editor_property('cast_shadows', (x in (3500.0, 7500.0)))
        c.set_editor_property('light_color', u.Color(255, 244, 228, 255))
pp = EAS.spawn_actor_from_class(u.PostProcessVolume, u.Vector(5500, 3000, Z0 + 1000), u.Rotator(0, 0, 0)); pp.set_folder_path(F); pp.set_actor_label('LabExposure')
pp.set_editor_property('unbound', False); pp.set_actor_scale3d(u.Vector(100.0, 140.0, 25.0))   # brush 200 cm -> 20000 x 28000 x 5000 cm
s = pp.get_editor_property('settings')
for k, v in (('override_auto_exposure_method', True), ('auto_exposure_method', u.AutoExposureMethod.AEM_MANUAL), ('override_auto_exposure_apply_physical_camera_exposure', True),
             ('auto_exposure_apply_physical_camera_exposure', False), ('override_auto_exposure_bias', True), ('auto_exposure_bias', EB)):
    s.set_editor_property(k, v)
pp.set_editor_property('settings', s); pp.set_editor_property('priority', 10.0)
LIGHTS = n
# ceiling: hides the house terrain/trees seen from below (landscape back faces are culled), makes the lab read as a hall
cl = EAS.spawn_actor_from_object(u.load_asset('/Engine/BasicShapes/Cube'), u.Vector(5500, 3000, Z0 + 2400), u.Rotator(0, 0, 0))
cl.set_actor_scale3d(u.Vector(200.0, 280.0, 0.5)); cl.set_folder_path(F); cl.set_actor_label('LabCeiling')
# lab environment switch (hides the house height fog in game while the player is in the lab)
env = EAS.spawn_actor_from_class(u.load_asset('/Game/Sphirus/Player/Traversal/Zones/BP_Sph_LabEnv').generated_class(), u.Vector(-800, 300, Z0 + 100), u.Rotator(0, 0, 0))
env.set_folder_path(F); env.set_actor_label('LabEnv')

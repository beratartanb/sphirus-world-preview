import unreal as u
w = u.get_editor_subsystem(u.UnrealEditorSubsystem).get_editor_world()
for a in u.GameplayStatics.get_all_actors_of_class(w, u.SkyLight):
    c = a.get_component_by_class(u.SkyLightComponent); c.recapture_sky(); print('RECAP', a.get_actor_label(), c.get_editor_property('intensity'))
for a in u.GameplayStatics.get_all_actors_of_class(w, u.DirectionalLight):
    c = a.get_component_by_class(u.DirectionalLightComponent); print('SUN', a.get_actor_label(), c.get_editor_property('intensity'), 'volscat', c.get_editor_property('volumetric_scattering_intensity'), 'srcangle', c.get_editor_property('light_source_angle'))

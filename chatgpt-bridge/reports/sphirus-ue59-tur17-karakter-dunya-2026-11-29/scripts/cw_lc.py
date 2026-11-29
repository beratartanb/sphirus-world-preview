import unreal as u
W = u.get_editor_subsystem(u.UnrealEditorSubsystem).get_editor_world()
A = {x.get_actor_label(): x for x in u.GameplayStatics.get_all_actors_of_class(W, u.Actor)}
for lab, cls in (('EX_Pond_CalmSurface', u.StaticMeshComponent), ('EX_Pond_CalystoLake', u.DynamicMeshComponent)):
    c = A[lab].get_components_by_class(cls)[0]
    print('CWLC', lab, {k: str(c.get_editor_property(k)) for k in ('lighting_channels', 'cast_shadow', 'affect_distance_field_lighting', 'visible_in_ray_tracing', 'receives_decals', 'translucency_sort_priority', 'render_in_main_pass', 'mobility')})
for a in u.GameplayStatics.get_all_actors_of_class(W, u.DirectionalLight):
    c = a.light_component; print('CWLC sun', a.get_actor_label(), str(c.get_editor_property('lighting_channels')), c.get_editor_property('specular_scale'), c.get_editor_property('intensity'))

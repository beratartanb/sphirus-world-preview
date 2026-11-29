import unreal as u
w = u.get_editor_subsystem(u.UnrealEditorSubsystem).get_editor_world()
print('DIRTYCHK maps', [p.get_name() for p in u.EditorLoadingAndSavingUtils.get_dirty_map_packages()], 'content', [p.get_name() for p in u.EditorLoadingAndSavingUtils.get_dirty_content_packages()][:20])
for lab in ('EX_PostRain_Sun', 'EX_PostRain_NeutralExposure', 'EX_Look_PPV_Interior', 'HearthGlow', 'EX_PostRain_Sky'):
    a = [x for x in u.GameplayStatics.get_all_actors_of_class(w, u.Actor) if x.get_actor_label() == lab]
    print('DIRTYCHK', lab, [x.get_outermost().get_name() for x in a])
print('DIRTYCHK levels', [l.get_outermost().get_name() for l in [w.get_editor_property('persistent_level')]], [s.get_editor_property('world_asset') for s in w.get_streaming_levels()] if hasattr(w, 'get_streaming_levels') else 'n/a')

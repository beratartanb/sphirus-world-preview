import unreal as u
print('DW maps', [p.get_name() for p in u.EditorLoadingAndSavingUtils.get_dirty_map_packages()], 'content', [p.get_name() for p in u.EditorLoadingAndSavingUtils.get_dirty_content_packages()][:10])
print('DW pie', u.get_editor_subsystem(u.UnrealEditorSubsystem).get_game_world() is not None)

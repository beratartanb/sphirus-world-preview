import unreal as u
pk = [p for p in u.EditorLoadingAndSavingUtils.get_dirty_map_packages() if p.get_name() in ('/Game/GraceRanger/Maps/L_GR_SphirusHouse', '/Game/GraceRanger/Maps/L_GR_CurrentHouseContent')]
print('SAVEMAPS17', [p.get_name() for p in pk], u.EditorLoadingAndSavingUtils.save_packages(pk, True))
print('SAVEMAPS17 DIRTY', [p.get_name() for p in u.EditorLoadingAndSavingUtils.get_dirty_map_packages()], [p.get_name() for p in u.EditorLoadingAndSavingUtils.get_dirty_content_packages()][:10])

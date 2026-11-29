import unreal as u
w = u.get_editor_subsystem(u.UnrealEditorSubsystem).get_editor_world()
for s in u.EditorLevelUtils.get_levels(w): print('CWL level', s.get_outer().get_name())
for a in u.GameplayStatics.get_all_actors_of_class(w, u.Actor):
    cn = a.get_class().get_name()
    if 'Calysto' in cn or 'Lake' in cn: print('CWL actor', a.get_actor_label(), cn, a.get_level().get_outer().get_name(), a.get_actor_location())
ar = u.AssetRegistryHelpers.get_asset_registry()
print('CWL extcontent deps', [str(x) for x in u.EditorAssetLibrary.find_package_referencers_for_asset('/Game/GraceRanger/Maps/L_GR_ExteriorContent', False)])

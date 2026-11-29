# w_savecw17.py (write, gated): round 17 Calysto lake - saves the new MI and the persistent map only.
import unreal as u
mi = u.load_asset('/Game/Sphirus/World/Water/MI_Sph_PondCalystoLake'); print('SAVECW17 mi', u.EditorAssetLibrary.save_loaded_asset(mi, False))
pk = [p for p in u.EditorLoadingAndSavingUtils.get_dirty_map_packages() if p.get_name() == '/Game/GraceRanger/Maps/L_GR_SphirusHouse']
print('SAVECW17 map', [p.get_name() for p in pk], u.EditorLoadingAndSavingUtils.save_packages(pk, True))
print('SAVECW17 DIRTY', [p.get_name() for p in u.EditorLoadingAndSavingUtils.get_dirty_map_packages()], [p.get_name() for p in u.EditorLoadingAndSavingUtils.get_dirty_content_packages()][:10])

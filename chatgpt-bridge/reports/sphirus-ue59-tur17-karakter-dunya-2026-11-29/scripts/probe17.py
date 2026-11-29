# probe17.py (read-only): round 17 baseline inventory of the live UE 5.9 editor.
import unreal as u, json
out = {}
ues = u.get_editor_subsystem(u.UnrealEditorSubsystem)
w = ues.get_editor_world(); out['editor_map'] = w.get_path_name() if w else None
out['default_maps'] = {k: u.SystemLibrary.get_project_directory() for k in []}
gm = u.GameplayStatics
ws = w.get_world_settings() if w else None
out['world_gamemode_override'] = str(ws.get_editor_property('default_game_mode')) if ws else None
cfg = open(u.Paths.project_config_dir() + 'DefaultEngine.ini', encoding='utf8', errors='replace').read()
out['ini_maps'] = [l for l in cfg.splitlines() if 'GameDefaultMap' in l or 'EditorStartupMap' in l or 'GlobalDefaultGameMode' in l]
gcfg = open(u.Paths.project_config_dir() + 'DefaultGame.ini', encoding='utf8', errors='replace').read() if True else ''
P = '/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player'
bp = u.load_asset(P); cdo = u.get_default_object(bp.generated_class())
comps = []
for c in u.SubobjectDataSubsystem and [] or []: pass
sk = []
for n in ('mesh', 'Manny'):
    try:
        c = cdo.get_editor_property(n) if n == 'mesh' else None
    except Exception: c = None
out['parent'] = bp.generated_class().get_super_class().get_path_name() if hasattr(bp.generated_class(), 'get_super_class') else ''
# component templates via the generated class CDO components
inst = []
for c in cdo.get_components_by_class(u.ActorComponent):
    d = {'name': c.get_name(), 'class': c.get_class().get_name()}
    if isinstance(c, u.SkeletalMeshComponent):
        m = c.get_skeletal_mesh_asset(); d['mesh'] = m.get_path_name() if m else None
        ac = c.get_editor_property('anim_class'); d['anim_class'] = ac.get_path_name() if ac else None
    if isinstance(c, u.CameraComponent): d['fov'] = c.get_editor_property('field_of_view')
    if isinstance(c, u.SpringArmComponent): d['arm'] = c.get_editor_property('target_arm_length')
    inst.append(d)
out['components'] = inst
ar = u.AssetRegistryHelpers.get_asset_registry()
def find(cls, path='/Game', limit=40):
    f = u.ARFilter(class_paths=[u.TopLevelAssetPath('/Script/' + cls[0], cls[1])], package_paths=[path], recursive_paths=True)
    return [str(a.package_name) for a in ar.get_assets(f)][:limit]
out['psd_sphirus'] = find(('PoseSearch', 'PoseSearchDatabase'), '/Game/Sphirus', 60)
out['rtg_player'] = find(('IKRig', 'IKRetargeter'), '/Game/Sphirus/Player', 20)
out['ctrl_rigs_player'] = find(('ControlRigDeveloper', 'ControlRigBlueprint'), '/Game/Sphirus/Player', 20)
out['camera_assets'] = find(('Engine', 'Blueprint'), '/Game/Sphirus/Player/Camera', 20)
out['blackeye_bps'] = find(('Engine', 'Blueprint'), '/Black_Eye', 400)
out['pbl_assets'] = find(('Engine', 'DataTable'), '/PBL_Database', 40)
pm = u.PluginBlueprintLibrary if hasattr(u, 'PluginBlueprintLibrary') else None
open(u.Paths.project_saved_dir() + 'UE59Work/r17/probe17.json', 'w', encoding='utf8').write(json.dumps(out, indent=1))
print('PROBE17 ok', out['editor_map'], len(inst), 'components')

# w_paoverride25.py (write, gated): set the driver Mesh physics_asset_override (builtins.PAOV: project path or '' for the vendor PA).
import unreal as u, builtins
bp = u.load_asset('/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player'); cdo = u.get_default_object(bp.generated_class())
p = getattr(builtins, 'PAOV', ''); cdo.get_editor_property('mesh').set_editor_property('physics_asset_override', u.load_asset(p) if p else None)
print('PAOV', cdo.get_editor_property('mesh').get_editor_property('physics_asset_override')); assert u.EditorAssetLibrary.save_loaded_asset(bp, False)

# w_swimclip19.py (write, gated): the retargeted Unarmed swim loop carries 441 cm/s root motion; as a looping DefaultSlot montage it would
# drive the capsule regardless of input -> project copy only: root motion off + root locked (the CMC swims, the clip only animates).
import unreal as u
assert not u.get_editor_subsystem(u.UnrealEditorSubsystem).get_game_world(), 'PIE running'
for n in ('/Game/Sphirus/Player/Anim/Unarmed/SphU_swimming_loop', '/Game/Sphirus/Player/Anim/Unarmed/SphU_walking_in_water'):
    a = u.load_asset(n); a.set_editor_property('enable_root_motion', False); a.set_editor_property('force_root_lock', True)
    print('SWIM19', n, a.get_editor_property('enable_root_motion'), a.get_editor_property('force_root_lock'), u.EditorAssetLibrary.save_loaded_asset(a, False))

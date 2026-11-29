# loadmap_discard.py (control): load the move-test map discarding unsaved in-memory changes of the house map (round 17: all intended
# changes were saved + verified after relaunch; the remaining dirt is recorder scene placement / lake construction on load).
import unreal as u
les = u.get_editor_subsystem(u.LevelEditorSubsystem)
print('LOADDISC', les.load_level('/Game/Sphirus/Test/L_Sph_MoveTest', unsaved_changes_policy=u.LevelEditorUnsavedChangesPolicy.DISCARD) if hasattr(u, 'LevelEditorUnsavedChangesPolicy') else 'nopolicy', u.get_editor_subsystem(u.UnrealEditorSubsystem).get_editor_world().get_path_name())

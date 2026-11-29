# loadmap_discard.py (control): load the house map discarding recorder scene placement on the move-test map (round 17: all intended
# changes were saved + verified after relaunch; the remaining dirt is recorder scene placement / lake construction on load).
import unreal as u
les = u.get_editor_subsystem(u.LevelEditorSubsystem)
print('LOADDISC', les.load_level('/Game/GraceRanger/Maps/L_GR_SphirusHouse', unsaved_changes_policy=u.LevelEditorUnsavedChangesPolicy.DISCARD) if hasattr(u, 'LevelEditorUnsavedChangesPolicy') else 'nopolicy', u.get_editor_subsystem(u.UnrealEditorSubsystem).get_editor_world().get_path_name())

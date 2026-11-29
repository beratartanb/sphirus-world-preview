import unreal as u, sys
sys.path.insert(0, u.Paths.project_dir() + 'Tools/ChatGPTBridge')
d = [x.get_name() for x in u.EditorLoadingAndSavingUtils.get_dirty_content_packages()] + [x.get_name() for x in u.EditorLoadingAndSavingUtils.get_dirty_map_packages()]
print('BRIDGEGO dirty', d)
import chatgpt_bridge; r = chatgpt_bridge.export_current_world(); print('BRIDGEGO started', r)

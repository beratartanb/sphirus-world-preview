# fps_run.py <TAG> <part,part,...>: run fps_battery.txt in PIE through Epic MCP execute_python (top-level await needs inline content)
import sys
sys.path.insert(0, r'C:\Users\berat\Documents\Unreal Projects\sphirus_UE59\Tools\ClaudeUnreal_20261105'); import umcp; umcp.init(); umcp.tool('list_toolsets', {})
src = open(r'C:\Users\berat\Documents\Unreal Projects\sphirus_UE59\Tools\AssetIntake_20261130\fps_battery.txt', encoding='utf-8').read()
code = 'TAG=%r\nPARTS=%r\n' % (sys.argv[1], sys.argv[2].split(',')) + src
r = umcp.tool('call_tool', {'toolset_name': 'editor_toolset.toolsets.python_scripting.PythonScriptingTools', 'tool_name': 'execute_python', 'arguments': {'script': {'language': 'Python', 'content': code}}})
print('RES', str(r)[:600])

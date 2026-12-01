# xp.py <snippet file> [NAME=pyliteral ...]: run a Python snippet in the editor through Epic MCP execute_python (top-level await allowed).
import sys
sys.path.insert(0, r'C:\Users\berat\Documents\Unreal Projects\sphirus_UE59\Tools\ClaudeUnreal_20261105'); import umcp; umcp.init(); umcp.tool('list_toolsets', {})
src = open(sys.argv[1], encoding='utf-8').read()
pre = ''.join(a.split('=', 1)[0] + '=' + a.split('=', 1)[1] + '\n' for a in sys.argv[2:])
r = umcp.tool('call_tool', {'toolset_name': 'editor_toolset.toolsets.python_scripting.PythonScriptingTools', 'tool_name': 'execute_python', 'arguments': {'script': {'language': 'Python', 'content': pre + src}}})
print(str(r)[:int(6000)])

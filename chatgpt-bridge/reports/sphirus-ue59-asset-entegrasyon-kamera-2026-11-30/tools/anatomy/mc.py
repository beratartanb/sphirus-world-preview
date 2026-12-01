# mc.py <Toolset.Tool> '<json args>': one Epic MCP tool call
import sys, json
sys.path.insert(0, r'C:\Users\berat\Documents\Unreal Projects\sphirus_UE59\Tools\ClaudeUnreal_20261105'); import umcp; umcp.init(); umcp.tool('list_toolsets', {})
ts, nm = sys.argv[1].rsplit('.', 1)
print(str(umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': json.loads(sys.argv[2]) if len(sys.argv) > 2 else {}}))[:4000])

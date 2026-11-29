# slate17.py <tool> [json args]: call an Epic MCP SlateInspectorToolset tool (editor UI automation); prints the result.
import sys, json, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'ClaudeUnreal_20261105')); import umcp; umcp.init()
sys.stdout.reconfigure(encoding='utf-8')
if sys.argv[1] == 'describe':
    d = umcp.tool('describe_tools', {'tool_names': ['SlateInspectorToolset.SlateInspectorToolset.' + n for n in sys.argv[2].split(',')]}); print(json.dumps(d, ensure_ascii=False)[:6000]); sys.exit()
umcp.tool('list_toolsets', {})
r = umcp.tool('call_tool', {'toolset_name': 'SlateInspectorToolset.SlateInspectorToolset', 'tool_name': sys.argv[1], 'arguments': json.loads(sys.argv[2]) if len(sys.argv) > 2 else {}})
s = json.dumps(r, ensure_ascii=False); print(s[:int(os.environ.get('MAXC', '12000'))])

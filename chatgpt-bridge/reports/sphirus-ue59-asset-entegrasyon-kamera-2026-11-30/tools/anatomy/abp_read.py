# abp_read.py <asset path> <graph name> <out file>: read an AnimBlueprint graph as DSL (python BlueprintDslTools; inspection, unresolved refs allowed)
import sys
sys.path.insert(0, r'C:\Users\berat\Documents\Unreal Projects\sphirus_UE59\Tools\ClaudeUnreal_20261105'); import umcp; umcp.init(); umcp.tool('list_toolsets', {})
a = sys.argv[1]; g = '%s.%s:%s' % (a, a.split('/')[-1], sys.argv[2])
r = umcp.tool('call_tool', {'toolset_name': 'editor_toolset.toolsets.blueprint.BlueprintDslTools', 'tool_name': 'read_graph_dsl', 'arguments': {'graph': {'refPath': g}, 'allow_unresolved_references': True}})
try: s = r['content']['returnValue']; open(sys.argv[3], 'w', encoding='utf-8').write(s); print('OK', len(s))
except Exception: print(str(r)[:1500])

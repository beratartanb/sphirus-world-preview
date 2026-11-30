# dsl_scope.py <assetPath> <scope> <outfile>: read ONE graph of a Blueprint as DSL (scoped read; whole-BP reads OOM the editor).
import sys
sys.path.insert(0, r'C:\Users\berat\Documents\Unreal Projects\sphirus_UE59\Tools\ClaudeUnreal_20261105'); import umcp; umcp.init(); umcp.tool('list_toolsets', {})
r = umcp.tool('call_tool', {'toolset_name': 'BlueprintToolsets.BlueprintDslToolset', 'tool_name': 'Read', 'arguments': {'assetPath': sys.argv[1], 'scope': sys.argv[2]}})
if isinstance(r.get('content'), str): print(str(r)[:800]); sys.exit(1)
rv = r['content']['returnValue']; open(sys.argv[3], 'w', encoding='utf-8').write(rv['dsl']); print('DSL', len(rv['dsl']), rv['revision'])

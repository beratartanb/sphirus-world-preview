import json, sys, os, re
sys.path.insert(0, 'Tools/ClaudeUnreal_20261105'); import umcp; umcp.init(); umcp.tool('list_toolsets', {})
pa = sys.argv[1]; r = umcp.tool('call_tool', {'toolset_name': 'BlueprintToolsets.BlueprintDslToolset', 'tool_name': 'Read', 'arguments': {'assetPath': pa, 'scope': ''}})
d = r['content']['returnValue']['dsl'] if isinstance(r.get('content'), dict) else str(r)
open('Saved/UE59Work/r17/' + pa.split('/')[-1] + '.dsl.txt', 'w', encoding='utf8').write(d); print('LEN', len(d))

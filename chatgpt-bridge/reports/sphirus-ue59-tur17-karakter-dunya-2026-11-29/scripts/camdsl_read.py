import json, sys, os, re
sys.path.insert(0, 'Tools/ClaudeUnreal_20261105'); import umcp; umcp.init(); umcp.tool('list_toolsets', {})
r = umcp.tool('call_tool', {'toolset_name': 'BlueprintToolsets.BlueprintDslToolset', 'tool_name': 'Read', 'arguments': {'assetPath': '/Game/Sphirus/Player/Camera/AC_Sph_Camera', 'scope': ''}})
d = r['content']['returnValue']['dsl']; open('Saved/UE59Work/r17/cam_dsl.txt', 'w', encoding='utf8').write(d)
print('LEN', len(d), 'fns', re.findall(r'\(fn `(\w+)`', d))

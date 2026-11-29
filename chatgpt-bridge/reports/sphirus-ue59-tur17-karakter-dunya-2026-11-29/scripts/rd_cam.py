import sys
sys.path.insert(0, 'C:/Users/berat/Documents/Unreal Projects/sphirus_UE59/Tools/ClaudeUnreal_20261105'); import umcp; umcp.init()
umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
for pa in sys.argv[1:]:
    r = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': pa, 'scope': ''})
    try: d = r['content']['returnValue']['dsl']
    except Exception: print('ERR', pa, str(r)[:300]); continue
    open('C:/Users/berat/Documents/Unreal Projects/sphirus_UE59/Saved/UE59Work/r17/' + pa.split('/')[-1] + '.dsl.txt', 'w', encoding='utf8').write(d); print('READ', pa, len(d))

import sys
sys.path.insert(0, 'C:/Users/berat/Documents/Unreal Projects/sphirus_UE59/Tools/ClaudeUnreal_20261105'); import umcp; umcp.init()
umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
PA = '/Game/Sphirus/Player/GASP/BP_Sph_GASPCharacter'
for sc in sys.argv[1:]:
    r = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': sc})
    try: print('=== ' + sc + '\n' + r['content']['returnValue']['dsl'][:6000])
    except Exception: print('=== ' + sc, str(r)[:400])

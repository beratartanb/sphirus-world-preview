# m_rm01_mcp.py: delete the pawn's own movement systems replaced by the pack moves (user 2026-12-01 "kendi hareketlerimizi sil"):
# LG ledge grab/hang, HC hang climb, DH drop-to-hang (crouch at an edge), WR wall-run steps, TA traversal assist (jump snap/assist),
# MS/MC own mantles, BR brace route, LS landing-tier montages, own jump montage (GR_JumpMont). Physical reactions (FL trip/impact, IMP)
# and CT_Over (routes contact to the pack traversal) stay. Edits = exact statements from a fresh whole-asset read (rm_build.py ->
# rm_edits.json); the read revision must still be current. Variables are left (unused).
import sys, json
sys.path.insert(0, r'C:\Users\berat\Documents\Unreal Projects\sphirus_UE59\Tools\ClaudeUnreal_20261105'); import umcp; umcp.init(); umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
PA = '/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player'; BP = PA + '.BP_HybridA_Player'
E = json.load(open(r'C:\Users\berat\Documents\Unreal Projects\sphirus_UE59\Saved\UE59Work\parkour\dsl\rm_edits.json', encoding='utf-8'))
E = [x for x in E if 'CT_OverOn' not in x['oldString']]
r = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': ''}); rv = r['content']['returnValue']; d = rv['dsl']
miss = [x['oldString'][:60] for x in E if d.count(x['oldString']) != 1]
print('EDITS', len(E), 'MISSING', miss)
if miss: sys.exit(1)
r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rv['revision'], 'scope': '', 'edits': E})
print('EDIT', 'ok' if not r2.get('isError') else str(r2)[:2500])
if not r2.get('isError'):
    print('COMPILE', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:300])

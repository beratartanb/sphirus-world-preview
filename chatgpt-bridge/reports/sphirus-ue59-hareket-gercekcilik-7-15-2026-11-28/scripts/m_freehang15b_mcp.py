# m_freehang15b_mcp.py (MCP, in-memory; after m_freehang15): the AAMS FreeHang DropToHang starts facing the drop (its root motion carried
# her back into the box after our turn-in-place) -> the crouch drop keeps SphL Braced_StandDropToIdle; the hang that follows is the free hang.
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'ClaudeUnreal_20261105')); import umcp; umcp.init()
umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
NL = chr(10); PA = '/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player'; BP = PA + '.BP_HybridA_Player'
r = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': ''}); rv = r['content']['returnValue']; L = rv['dsl'].split(NL)
D = '/Game/Sphirus/Player/Anim/Ledge/'; a = 'SphL_AS_Ledge_FreeHang_DropToHang'; b = 'SphL_AS_Ledge_Braced_StandDropToIdle'
o = '"%s%s.%s"' % (D, a, a); ix = [i for i, x in enumerate(L) if o in x]; assert len(ix) == 1, ix
edits = [{'oldString': L[ix[0]], 'newString': L[ix[0]].replace(o, '"%s%s.%s"' % (D, b, b))}]
r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rv['revision'], 'scope': '', 'edits': edits})
print('FREEHANGB', 'ok' if not (isinstance(r2, dict) and r2.get('isError')) else str(r2)[:2000], str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:200])

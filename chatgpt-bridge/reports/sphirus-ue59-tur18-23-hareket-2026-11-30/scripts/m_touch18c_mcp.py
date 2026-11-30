# m_touch18c_mcp.py (MCP, in-memory): fix m_touch18 - the touch alpha must apply when NO ledge hand is active (condition was inverted).
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'ClaudeUnreal_20261105')); import umcp; umcp.init()
umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
NL = chr(10); BQ = chr(96); PA = '/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player'; BP = PA + '.BP_HybridA_Player'
rv = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': ''})['content']['returnValue']; L = rv['dsl'].split(NL); E = []
for s in ('L', 'R'):
    a = [x for x in L if 'ABP_Sph_Body_GASP.LedgeA' + s + BQ + ' (' in x]; assert len(a) == 1; a = a[0]
    old = '(> (' + BQ + 'self.LH_A' + s + BQ + ') 0.02)'; assert a.count(old) == 1, a[:300]
    E.append({'oldString': a, 'newString': a.replace(old, '(< (' + BQ + 'self.LH_A' + s + BQ + ') 0.02)')})
r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rv['revision'], 'scope': '', 'edits': E})
print('EDIT', 'ok' if not (isinstance(r2, dict) and r2.get('isError')) else str(r2)[:800])
print('TOUCH18C', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:200])

# m_stepbob17f_mcp.py (MCP, in-memory): remove the SB_D1..3 debug lines (and their variables) from AC_Sph_Camera.
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'ClaudeUnreal_20261105')); import umcp; umcp.init()
umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
NL = chr(10); BQ = chr(96); PA = '/Game/Sphirus/Player/Camera/AC_Sph_Camera'; BP = PA + '.AC_Sph_Camera'
rv = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': ''})['content']['returnValue']; L = rv['dsl'].split(NL)
i = [k for k, x in enumerate(L) if x.startswith('    (set ' + BQ + 'self.SB_D')]; print('dbg', i)
if i:
    old = NL.join(L[i[0] - 1:i[-1] + 1]); new = L[i[0] - 1]
    r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rv['revision'], 'scope': '', 'edits': [{'oldString': old, 'newString': new}]})
    print('EDIT', 'ok' if not (isinstance(r2, dict) and r2.get('isError')) else str(r2)[:800])
T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False})
for n in ('SB_D1', 'SB_D2', 'SB_D3'):
    print(n, str(T('BlueprintToolsets.BlueprintToolset.RemoveVariable', {'blueprint': {'refPath': BP}, 'variableName': n}))[:120])
print(str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:200])
d = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': ''})['content']['returnValue']['dsl']
print('VERIFY dbg', d.count('SB_D'), 'sbz', d.count('self.SB_Z' + BQ), 'handheld', d.count('BP_CameraShake_Handheld.BP_CameraShake_Handheld_C'), 'mild', d.count('Handheld_Mild_C'))

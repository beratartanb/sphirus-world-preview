# m_catw13_mcp.py (MCP, in-memory; after m_armtw13): clearance -> humeral EXTERNAL rotation (2026-11-27). Probe s13_tZ: VI_Arm Z = humeral
# twist (+15 deg moved the jogging hands 4-5 cm medially, elbow unchanged; X is shoulder flexion/extension). The clearance servo output
# CA_L/R (deg, fast rise) now also drives -CA_TW x CA_L on that axis: the hand turns away from the hip while the elbow stays close.
import json, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'ClaudeUnreal_20261105')); import umcp; umcp.init()
umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
NL = chr(10); PA = '/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player'; BP = PA + '.BP_HybridA_Player'
have = json.dumps(T('BlueprintToolsets.BlueprintToolset.ListVariables', {'blueprint': {'refPath': BP}}))
if '"CA_TW"' not in have:
    T('BlueprintToolsets.BlueprintToolset.AddVariable', {'blueprint': {'refPath': BP}, 'name': 'CA_TW', 'typeName': 'float'}); T('BlueprintToolsets.BlueprintToolset.SetVariableInstanceEditable', {'blueprint': {'refPath': BP}, 'variableName': 'CA_TW', 'bInstanceEditable': True})
T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False})
r = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': ''}); rv = r['content']['returnValue']; L = rv['dsl'].split(NL)
if any('CA_TW`' in x for x in L): print('CATW already'); sys.exit()
ABP = '/Game/Sphirus/Player/GASP/ABP_Sph_Body_GASP'; edits = []
for s_, vz in (('L', 'AT_Z'), ('R', 'ATR_Z')):
    a = [i for i, x in enumerate(L) if x.strip().startswith('(set `%s.VI_Arm%s`' % (ABP, s_))]; assert len(a) == 1, (s_, a)
    x = L[a[0]]; old = '0.0 (`self.%s`)))' % vz; assert x.count(old) == 1, x.count(old)
    edits.append({'oldString': x, 'newString': x.replace(old, '0.0 (- (`self.%s`) (* (`self.CA_TW`) (`self.CA_%s`)))))' % (vz, s_))})
r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rv['revision'], 'scope': '', 'edits': edits})
print('CATW', 'ok' if not (isinstance(r2, dict) and r2.get('isError')) else str(r2)[:2500], str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:200])

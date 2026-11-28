# m_palmroll15_mcp.py (MCP, in-memory): forearm roll trim (2026-11-28 user: palms turned too far forward, hands floating). Measured
# (v56_base, palm normal yaw in the actor frame): visible palms face 13-24 deg forward of medial in idle / walk, the driver clip 14-32 deg
# backward -> visible ~38 deg more supinated (retarget / layers, not the twist layers: CA_TW / TWF / EL off changed nothing).
# VI_ForeL / VI_ForeR X (forearm roll) + PR_L / PR_R.
import json, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'ClaudeUnreal_20261105')); import umcp; umcp.init()
umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
NL = chr(10); BQ = chr(96); PA = '/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player'; BP = PA + '.BP_HybridA_Player'
have = json.dumps(T('BlueprintToolsets.BlueprintToolset.ListVariables', {'blueprint': {'refPath': BP}}))
for n in ('PR_L', 'PR_R'):
    if '"%s"' % n not in have:
        T('BlueprintToolsets.BlueprintToolset.AddVariable', {'blueprint': {'refPath': BP}, 'name': n, 'typeName': 'float'})
        T('BlueprintToolsets.BlueprintToolset.SetVariableInstanceEditable', {'blueprint': {'refPath': BP}, 'variableName': n, 'bInstanceEditable': True})
T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False})
r = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': ''}); rv = r['content']['returnValue']; L = rv['dsl'].split(NL)
if any('PR_L' + BQ in x for x in L): print('PALMROLL already'); sys.exit()
edits = []
for s in ('L', 'R'):
    a = [i for i, x in enumerate(L) if x.strip().startswith('(set ' + BQ + '/Game/Sphirus/Player/GASP/ABP_Sph_Body_GASP.VI_Fore' + s + BQ)]; assert len(a) == 1
    x = L[a[0]]; tail = ' _asabp_sph_body_gasp)'; ti = x.rindex(tail)
    head = '(set ' + BQ + '/Game/Sphirus/Player/GASP/ABP_Sph_Body_GASP.VI_Fore' + s + BQ + ' '; k = x.index(head) + len(head); expr = x[k:ti]
    edits.append({'oldString': x, 'newString': x[:k] + '(+ ' + expr + ' (' + BQ + 'KismetMathLibrary.MakeVector' + BQ + ' (' + BQ + 'self.PR_' + s + BQ + ') 0.0 0.0))' + tail})
r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rv['revision'], 'scope': '', 'edits': edits})
print('PALMROLL', 'ok' if not (isinstance(r2, dict) and r2.get('isError')) else str(r2)[:2000], str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:200])

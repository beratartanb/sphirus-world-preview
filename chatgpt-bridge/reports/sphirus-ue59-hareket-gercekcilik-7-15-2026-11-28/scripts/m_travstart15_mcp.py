# m_travstart15_mcp.py (MCP, in-memory): traversal montage start time from the ledge distance (2026-11-28 user: vaulting objects is
# abrupt and the body goes through them). Measured (v62): our check plays the GASP hurdle / mantle / climb montages from t = 0 whatever the
# distance, but the clips start 441 / 389 / 391 cm before the ledge (root run-in ~412 / 376 / 344 cm/s, GASP picks the start by its
# distance_from_ledge curve): from 166 cm the run-in carried the capsule through the box at floor height, then the warp snapped it back
# 150 cm and the vault arc played. StartTime = TR_StK x clamp((R0 - D) / V, 0, Tmax), D = horizontal actor -> front ledge distance.
import json, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'ClaudeUnreal_20261105')); import umcp; umcp.init()
umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
NL = chr(10); BQ = chr(96); PA = '/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player'; BP = PA + '.BP_HybridA_Player'
have = json.dumps(T('BlueprintToolsets.BlueprintToolset.ListVariables', {'blueprint': {'refPath': BP}}))
if '"TR_StK"' not in have:
    T('BlueprintToolsets.BlueprintToolset.AddVariable', {'blueprint': {'refPath': BP}, 'name': 'TR_StK', 'typeName': 'float'})
    T('BlueprintToolsets.BlueprintToolset.SetVariableInstanceEditable', {'blueprint': {'refPath': BP}, 'variableName': 'TR_StK', 'bInstanceEditable': True})
    T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False})
r = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': ''}); rv = r['content']['returnValue']; L = rv['dsl'].split(NL)
if any('TR_StK' + BQ in x for x in L): print('TRAVSTART already'); sys.exit()
def K(f): return BQ + 'KismetMathLibrary.' + f + BQ
def S(v): return '(' + BQ + 'self.' + v + BQ + ')'
D = '(%s (- (%s (.x %s) (.y %s) 0.0) (%s (.x (%sself.K2_GetActorLocation%s)) (.y (%sself.K2_GetActorLocation%s)) 0.0)))' % (K('VSizeXY'), K('MakeVector'), S('GT_P'), S('GT_P'), K('MakeVector'), BQ, BQ, BQ, BQ)
P = {'Hurdle': (441.0, 412.0, 0.8), 'Mantle': (389.0, 376.0, 0.7), 'Climb': (391.0, 344.0, 0.7)}
idx = [i for i, x in enumerate(L) if ':' + BQ + 'StartTime' + BQ + ' 0.0' in x]; print('lines', len(idx))
edits = []
for i in idx:
    ctx = L[i - 1] + L[i]; kind = [k for k in P if '/Traversal/' + k + '/' in ctx]; assert len(kind) == 1, (i, kind)
    R0, V, TM = P[kind[0]]
    e = '(* %s (%s (/ (- %s %s) %s) 0.0 %s))' % (S('TR_StK'), K('FClamp'), R0, D, V, TM)
    x = L[i]; assert x.count(':' + BQ + 'StartTime' + BQ + ' 0.0') == 1
    edits.append({'oldString': x, 'newString': x.replace(':' + BQ + 'StartTime' + BQ + ' 0.0', ':' + BQ + 'StartTime' + BQ + ' ' + e)})
r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rv['revision'], 'scope': '', 'edits': edits})
print('TRAVSTART', 'ok' if not (isinstance(r2, dict) and r2.get('isError')) else str(r2)[:3000], str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:300])

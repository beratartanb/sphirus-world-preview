# m_touch18b_mcp.py (MCP, in-memory, after m_touch18): r18_touch1 showed the shoulder-socket trace origin moves with the reach itself
# (distance 42-58 cm swinging, palm <-> fingertip flips). Trace origin = actor location + EN_Z up + side x EN_SW (stable body point); the
# measured distance is smoothed (EN_D* FInterpTo 6/s) so the palm / fingertip choice holds. ONE batched edit.
import json, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'ClaudeUnreal_20261105')); import umcp; umcp.init()
umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
NL = chr(10); BQ = chr(96); PA = '/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player'; BP = PA + '.BP_HybridA_Player'
have = json.dumps(T('BlueprintToolsets.BlueprintToolset.ListVariables', {'blueprint': {'refPath': BP}}))
if '"EN_SW"' not in have:
    T('BlueprintToolsets.BlueprintToolset.AddVariable', {'blueprint': {'refPath': BP}, 'name': 'EN_SW', 'typeName': 'float'})
    T('BlueprintToolsets.BlueprintToolset.SetVariableInstanceEditable', {'blueprint': {'refPath': BP}, 'variableName': 'EN_SW', 'bInstanceEditable': True})
    T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False})
def K(f): return BQ + 'KismetMathLibrary.' + f + BQ
def S(v): return '(' + BQ + 'self.' + v + BQ + ')'
def V3(x, y, z): return '(%s %s %s %s)' % (K('MakeVector'), x, y, z)
def SC(v, k): return '(* %s %s)' % (v, V3(k, k, k))
RGT = '(%sself.GetActorRightVector%s)' % (BQ, BQ); LOC = '(%sself.K2_GetActorLocation%s)' % (BQ, BQ)
DT = '(%s %s 0.004 0.05)' % (K('FClamp'), S('GR_PDt'))
rv = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': ''})['content']['returnValue']; L = rv['dsl'].split(NL)
edits = []
for s, sg, up in (('L', '-1.0', 'upperarm_l'), ('R', '1.0', 'upperarm_r')):
    old_st = '(- (%sSceneComponent.GetSocketLocation%s (%sself.Manny%s) "%s") %s)' % (BQ, BQ, BQ, BQ, up, V3('0.0', '0.0', S('EN_Z')))
    new_st = '(+ %s (+ %s %s))' % (LOC, V3('0.0', '0.0', S('EN_Z')), SC(RGT, '(* %s %s)' % (sg, S('EN_SW'))))
    for x in L:
        if old_st not in x: continue
        y = x.replace(old_st, new_st)
        if x.strip().startswith('(set ' + BQ + 'self.EN_D' + s + BQ + ' ('):
            a0 = y.index('(set ' + BQ + 'self.EN_D' + s + BQ) + len('(set ' + BQ + 'self.EN_D' + s + BQ) + 1; inner = y[a0:y.rstrip().rindex(')')]
            y = y[:a0] + '(%s 999.0 (%s (%s %s 120.0) %s %s 6.0) (> %s 500.0))' % (K('SelectFloat'), K('FInterpTo'), K('FMin'), S('EN_D' + s), '(%s %s 120.0)' % (K('FMin'), inner), DT, inner) + ')'
        edits.append({'oldString': x, 'newString': y})
seen = set(); E2 = []
for e in edits:
    if e['oldString'] in seen: continue
    seen.add(e['oldString']); assert rv['dsl'].count(e['oldString']) == 1, e['oldString'][:90]; E2.append(e)
# merge edits touching the same line (trace bind line and EN_D line are different lines) - all unique
r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rv['revision'], 'scope': '', 'edits': E2})
print('EDIT', len(E2), 'ok' if not (isinstance(r2, dict) and r2.get('isError')) else str(r2)[:1500])
print('TOUCH18B', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:300])

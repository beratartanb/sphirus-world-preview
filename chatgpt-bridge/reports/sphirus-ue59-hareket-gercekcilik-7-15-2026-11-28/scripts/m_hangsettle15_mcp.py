# m_hangsettle15_mcp.py (MCP, in-memory; after m_freehang15b): every hang entry leaves the capsule where its own clip put it (the braced
# drop clip ends ~33 cm off the face; the free-hang pose hangs under the hands -> hands 30+ cm out, IK cannot reach). In the hang idle
# (LG_State 2) the capsule eases toward LG_C along the wall normal and in height only (lateral shimmy motion untouched), rate LG_SetK /s.
import json, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'ClaudeUnreal_20261105')); import umcp; umcp.init()
umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
NL = chr(10); BQ = chr(96); PA = '/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player'; BP = PA + '.BP_HybridA_Player'
have = json.dumps(T('BlueprintToolsets.BlueprintToolset.ListVariables', {'blueprint': {'refPath': BP}}))
if '"LG_SetK"' not in have:
    T('BlueprintToolsets.BlueprintToolset.AddVariable', {'blueprint': {'refPath': BP}, 'name': 'LG_SetK', 'typeName': 'float'})
    T('BlueprintToolsets.BlueprintToolset.SetVariableInstanceEditable', {'blueprint': {'refPath': BP}, 'variableName': 'LG_SetK', 'bInstanceEditable': True})
    T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False})
r = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': ''}); rv = r['content']['returnValue']; L = rv['dsl'].split(NL)
if any('LG_SetK' + BQ in x for x in L): print('HANGSETTLE already'); sys.exit()
def K(f): return BQ + 'KismetMathLibrary.' + f + BQ
def S(v): return '(' + BQ + 'self.' + v + BQ + ')'
ACT = '(%sself.K2_GetActorLocation%s self)' % (BQ, BQ)
N2 = '(%s (.x %s) (.y %s))' % (K('MakeVector'), S('LG_N'), S('LG_N'))
DN = '(%s (- %s %s) %s)' % (K('Dot_VectorVector'), S('LG_C'), ACT, N2)
KK = '(%s (* %s %s) 0.0 1.0)' % (K('FClamp'), S('LG_SetK'), S('GR_PDt'))
DEL = '(+ (* %s %s) (%s 0.0 0.0 (- (.z %s) (.z %s))))' % (N2, DN, K('MakeVector'), S('LG_C'), ACT)
a = [i for i, x in enumerate(L) if x.strip().startswith('(set ' + BQ + 'self.LH_TL' + BQ + ' ')][0]
x = L[a]; ind = x[:len(x) - len(x.lstrip())]
blk = [ind + '(if (and (and (> %s 1.5) (< %s 2.5)) (> %s 0.0))' % (S('LG_State'), S('LG_State'), S('LG_SetK')),
       ind + '  (%sself.K2_SetActorLocation%s self (+ %s (* %s %s)) false true))' % (BQ, BQ, ACT, DEL, KK)]
r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rv['revision'], 'scope': '', 'edits': [{'oldString': x, 'newString': NL.join(blk) + NL + x}]})
print('HANGSETTLE', 'ok' if not (isinstance(r2, dict) and r2.get('isError')) else str(r2)[:2000], str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:200])

# m_runarm18b_mcp.py (MCP, in-memory, after m_runarm18): A/B r18_arm1..4 -> sprint fixed (hand-behind height 23 -> 15 cm, hip-in 0),
# jog right hand still inside the hip 6 % of frames BESIDE the hip (not behind) and the jog left hand still rises 21 cm behind
# (GASP jog elbow flexion). (1) hip-clearance abduction window = hand beside the hip front OR back (|fore-aft| 20 -> 8 cm), not only
# behind; (2) RA_EL/RA_ER: elbow opening (forearm flexion -, VI_Fore Z = EL_Y flexion) x run weight x back-reach, so the hand stays
# low on the back-swing. ONE batched DSL edit (repeated 300 KB reads OOM-crashed the editor).
import json, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'ClaudeUnreal_20261105')); import umcp; umcp.init()
umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
NL = chr(10); BQ = chr(96); PA = '/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player'; BP = PA + '.BP_HybridA_Player'
have = json.dumps(T('BlueprintToolsets.BlueprintToolset.ListVariables', {'blueprint': {'refPath': BP}}))
for n, ed in (('RA_EL', 0), ('RA_ER', 0), ('RA_KE', 1)):
    if '"%s"' % n not in have:
        T('BlueprintToolsets.BlueprintToolset.AddVariable', {'blueprint': {'refPath': BP}, 'name': n, 'typeName': 'float'})
        if ed: T('BlueprintToolsets.BlueprintToolset.SetVariableInstanceEditable', {'blueprint': {'refPath': BP}, 'variableName': n, 'bInstanceEditable': True})
T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False})
def K(f): return BQ + 'KismetMathLibrary.' + f + BQ
def S(v): return '(' + BQ + 'self.' + v + BQ + ')'
def SET(v, e): return '(set ' + BQ + 'self.' + v + BQ + ' ' + e + ')'
DT = '(%s %s 0.004 0.05)' % (K('FClamp'), S('GR_PDt'))
def SOCK(b): return '(%sSceneComponent.GetSocketLocation%s (%sself.Manny%s) "%s")' % (BQ, BQ, BQ, BQ, b)
def REL(h): return '(- %s %s)' % (SOCK(h), SOCK('pelvis'))
FWD = '(%sself.GetActorForwardVector%s)' % (BQ, BQ)
def BACK(h): return '(* -1.0 (%s %s %s))' % (K('Dot_VectorVector'), REL(h), FWD)
def MR(x, a, b, c, d): return '(%s %s %s %s %s %s)' % (K('MapRangeClamped'), x, a, b, c, d)
rv = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': ''})['content']['returnValue']; L = rv['dsl'].split(NL)
if 'self.RA_EL' + BQ + ' (' in rv['dsl']: print('RUNARM18B already'); sys.exit()
edits = []
for s, h in (('L', 'hand_l'), ('R', 'hand_r')):
    y = [x for x in L if x.strip().startswith(SET('RA_Y' + s, '')[:-2] + ' ')]; assert len(y) == 1; y = y[0]
    old_w = MR(BACK(h), '-14.0', '-4.0', '0.0', '1.0'); assert y.count(old_w) == 1, s
    new_w = MR('(%s %s)' % (K('Abs'), BACK(h)), '20.0', '8.0', '0.0', '1.0')
    ind = y[:len(y) - len(y.lstrip())]
    be = '(* (* %s %s) %s)' % (S('RA_W'), S('RA_KE'), MR(BACK(h), S('RA_B0'), '(+ %s %s)' % (S('RA_B0'), S('RA_B1')), '0.0', '1.0'))
    edits.append({'oldString': y, 'newString': y.replace(old_w, new_w) + NL + ind + SET('RA_E' + s, '(%s %s %s %s %s)' % (K('FInterpTo'), S('RA_E' + s), be, DT, S('RA_S')))})
    w = [x for x in L if 'ABP_Sph_Body_GASP.VI_Fore' + s + BQ + ' (' in x]; assert len(w) == 1, (s, len(w)); w = w[0]
    a = w.index('ABP_Sph_Body_GASP.VI_Fore' + s + BQ) + len('ABP_Sph_Body_GASP.VI_Fore' + s + BQ) + 1
    d = 0
    for k in range(a, len(w)):
        if w[k] == '(': d += 1
        elif w[k] == ')':
            d -= 1
            if d == 0: break
    expr = w[a:k + 1]
    edits.append({'oldString': w, 'newString': w[:a] + '(- %s (%s 0.0 0.0 %s))' % (expr, K('MakeVector'), S('RA_E' + s)) + w[k + 1:]})
for e in edits: assert rv['dsl'].count(e['oldString']) == 1, e['oldString'][:90]
r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rv['revision'], 'scope': '', 'edits': edits})
print('EDIT', 'ok' if not (isinstance(r2, dict) and r2.get('isError')) else str(r2)[:1200])
print('RUNARM18B', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:200])

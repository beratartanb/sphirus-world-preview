# m_armfix14_mcp.py (MCP, in-memory; after m_runswing13): user (2026-11-28): run / sprint elbows lift too far back, arms open too wide, left
# arm wanders while walking, sprint stop flails the arms. Measured: the swing layer's back bias raised the elbow over the shoulder on the back
# swing (sprint elbow-up p95 -2.6 -> +6.5 cm) and amplified the stop clip (hand speed p95 392 -> 485 cm/s); the clearance servo raised the
# abduction (jog p50 L 18 -> 14 deg without it); with the servo off the left arm is still ~9 deg more open at sprint (clip / retarget).
# (1) per-side abduction trim channel: VI_Arm Y gets ATY_L / ATY_R (= AS_W x ATY_LK / ATY_RK, run-speed weighted);
# (2) stop damping: AS_SW (input released, still moving > 40 cm/s, on the ground; eased 6 /s) adds + AS_KS x D on the flexion channel
#     (opposes the clip's swing D = hand forward offset minus its slow mean); the run weight AS_W now also needs stick input.
import json, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'ClaudeUnreal_20261105')); import umcp; umcp.init()
umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
NL = chr(10); BQ = chr(96); PA = '/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player'; BP = PA + '.BP_HybridA_Player'
have = json.dumps(T('BlueprintToolsets.BlueprintToolset.ListVariables', {'blueprint': {'refPath': BP}}))
for n, ed in (('ATY_L', 0), ('ATY_R', 0), ('ATY_LK', 1), ('ATY_RK', 1), ('AS_SW', 0), ('AS_KS', 1)):
    if '"%s"' % n not in have:
        T('BlueprintToolsets.BlueprintToolset.AddVariable', {'blueprint': {'refPath': BP}, 'name': n, 'typeName': 'float'})
        if ed: T('BlueprintToolsets.BlueprintToolset.SetVariableInstanceEditable', {'blueprint': {'refPath': BP}, 'variableName': n, 'bInstanceEditable': True})
T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False})
r = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': ''}); rv = r['content']['returnValue']; L = rv['dsl'].split(NL)
if any('AS_SW' + BQ in x for x in L): print('ARMFIX14 already'); sys.exit()
def K(f): return BQ + 'KismetMathLibrary.' + f + BQ
def S(v): return '(' + BQ + 'self.' + v + BQ + ')'
def SET(v, e): return '(set ' + BQ + 'self.' + v + BQ + ' ' + e + ')'
SP = '(%s (%sself.GetVelocity%s))' % (K('VSizeXY'), BQ, BQ)
GND = '(%sNavMovementComponent.IsMovingOnGround%s (%sself.CharacterMovement%s))' % (BQ, BQ, BQ, BQ)
INP = '(> (+ (%s %s) (%s %s)) 0.1)' % (K('Abs'), S('GR_RawX'), K('Abs'), S('GR_RawY'))
edits = []
# (1) VI_Arm Y channel
for s_, vx, vy in (('L', 'AT_X', 'ATY_L'), ('R', 'ATR_X', 'ATY_R')):
    a = [i for i, x in enumerate(L) if x.strip().startswith('(set ' + BQ + '/Game/Sphirus/Player/GASP/ABP_Sph_Body_GASP.VI_Arm' + s_ + BQ)]; assert len(a) == 1
    x = L[a[0]]; o = '(%s %s 0.0 ' % (K('MakeVector'), S(vx)); assert x.count(o) == 1, x.count(o)
    edits.append({'oldString': x, 'newString': x.replace(o, '(%s %s %s ' % (K('MakeVector'), S(vx), S(vy)))})
# (2) run weight needs input; stop weight; damping; trims
a = [i for i, x in enumerate(L) if x.strip().startswith('(set ' + BQ + 'self.AS_W' + BQ + ' ')]; assert len(a) == 1
x = L[a[0]]; o = '(%s 1.0 0.0 %s)' % (K('SelectFloat'), GND); assert x.count(o) == 1, x[:300]
ind = x[:len(x) - len(x.lstrip())]
nw = x.replace(o, '(%s 1.0 0.0 (and %s %s))' % (K('SelectFloat'), GND, INP))
stop = ind + SET('AS_SW', '(%s %s (%s 1.0 0.0 (and (and %s (not %s)) (> %s 40.0))) %s 6.0)' % (K('FInterpTo'), S('AS_SW'), K('SelectFloat'), GND, INP, SP, S('GR_PDt')))
trims = [ind + SET('ATY_L', '(* %s %s)' % (S('AS_W'), S('ATY_LK'))), ind + SET('ATY_R', '(* %s %s)' % (S('AS_W'), S('ATY_RK')))]
edits.append({'oldString': x, 'newString': nw + NL + stop + NL + NL.join(trims)})
FWD = '(%sself.GetActorForwardVector%s self)' % (BQ, BQ)
def HF(b): return '(%s (- (%sSceneComponent.GetSocketLocation%s (%sself.Mesh%s) "%s") (%sSceneComponent.GetSocketLocation%s (%sself.Mesh%s) "pelvis")) %s)' % (K('Dot_VectorVector'), BQ, BQ, BQ, BQ, b, BQ, BQ, BQ, BQ, FWD)
for var, m, b in (('AT_X', 'AS_ML', 'hand_l'), ('ATR_X', 'AS_MR', 'hand_r')):
    a = [i for i, x in enumerate(L) if x.strip().startswith('(set ' + BQ + 'self.' + var + BQ + ' (* ' + S('AS_W'))]; assert len(a) == 1, (var, a)
    x = L[a[0]]; head = '(set ' + BQ + 'self.' + var + BQ + ' '; k = x.index(head) + len(head); expr = x[k:x.rstrip().rindex(')')]
    edits.append({'oldString': x, 'newString': x[:k] + '(+ %s (* %s (* %s (- %s %s))))' % (expr, S('AS_SW'), S('AS_KS'), HF(b), S(m)) + ')'})
r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rv['revision'], 'scope': '', 'edits': edits})
print('ARMFIX14', 'ok' if not (isinstance(r2, dict) and r2.get('isError')) else str(r2)[:2500], str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:200])

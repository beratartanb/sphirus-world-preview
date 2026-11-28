# m_runswing13_mcp.py (MCP, in-memory): run arm swing (2026-11-28, user: "koşarken kollar çok kısa bir tekrarda gibi ... sürekli aynı yere
# savruluyormuş gibi ... daha doğal olmalı, sol kol salınımı da hala birazcık var"). Measured: the jog hand arc sits in front of the body
# (driver clip +34..-2 cm, visible +34..-8.5 relative to the pelvis): the hands never pass the hip -> short pumping in front of the chest.
# Swing layer on the upper-arm flexion channel (VI_Arm X = AT_X / ATR_X, + = arm back), weight AS_W = on ground x speed 250..450 cm/s:
#   AT_X = AS_W x (AS_Bias - AS_K x D x (1 + AS_N x variation))   D = driver hand forward offset over the pelvis (actor frame) minus its slow
#   mean (FInterpTo 1.5 /s) - the clip's own swing phase, amplified; variation = two incommensurate sines per side (no two strides identical).
# CA_RunK scales the reactive clearance servo target at run speed (its stride-to-stride firing added variance, mostly on the left arm).
import json, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'ClaudeUnreal_20261105')); import umcp; umcp.init()
umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
NL = chr(10); BQ = chr(96); PA = '/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player'; BP = PA + '.BP_HybridA_Player'
have = json.dumps(T('BlueprintToolsets.BlueprintToolset.ListVariables', {'blueprint': {'refPath': BP}}))
for n, ed in (('AS_Bias', 1), ('AS_K', 1), ('AS_N', 1), ('AS_W', 0), ('AS_ML', 0), ('AS_MR', 0), ('CA_RunK', 1)):
    if '"%s"' % n not in have:
        T('BlueprintToolsets.BlueprintToolset.AddVariable', {'blueprint': {'refPath': BP}, 'name': n, 'typeName': 'float'})
        if ed: T('BlueprintToolsets.BlueprintToolset.SetVariableInstanceEditable', {'blueprint': {'refPath': BP}, 'variableName': n, 'bInstanceEditable': True})
T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False})
r = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': ''}); rv = r['content']['returnValue']; L = rv['dsl'].split(NL)
if any('AS_ML' + BQ in x for x in L): print('RUNSWING already'); sys.exit()
def K(f): return BQ + 'KismetMathLibrary.' + f + BQ
def S(v): return '(' + BQ + 'self.' + v + BQ + ')'
def SET(v, e): return '(set ' + BQ + 'self.' + v + BQ + ' ' + e + ')'
SP = '(%s (%sself.GetVelocity%s))' % (K('VSizeXY'), BQ, BQ)
GND = '(%sNavMovementComponent.IsMovingOnGround%s (%sself.CharacterMovement%s))' % (BQ, BQ, BQ, BQ)
FWD = '(%sself.GetActorForwardVector%s self)' % (BQ, BQ)
def HF(b): return '(%s (- (%sSceneComponent.GetSocketLocation%s (%sself.Mesh%s) "%s") (%sSceneComponent.GetSocketLocation%s (%sself.Mesh%s) "pelvis")) %s)' % (K('Dot_VectorVector'), BQ, BQ, BQ, BQ, b, BQ, BQ, BQ, BQ, FWD)
TM = '(%sself.GetGameTimeSinceCreation%s self)' % (BQ, BQ)
def VAR(a, b, ph): return '(* (%s (+ (* %s %s) %s)) (%s (* %s %s)))' % (K('Sin'), TM, a, ph, K('Sin'), TM, b)
edits = []
g = [i for i, x in enumerate(L) if x.strip() == '(' + BQ + 'self.GR_Foot' + BQ + ')']; assert len(g) == 1
x = L[g[0]]; ind = x[:len(x) - len(x.lstrip())]
blk = [ind + SET('AS_W', '(%s %s (* (%s 1.0 0.0 %s) (%s %s 250.0 450.0 0.0 1.0)) %s 4.0)' % (K('FInterpTo'), S('AS_W'), K('SelectFloat'), GND, K('MapRangeClamped'), SP, S('GR_PDt'))),
       ind + SET('AS_ML', '(%s %s %s %s 1.5)' % (K('FInterpTo'), S('AS_ML'), HF('hand_l'), S('GR_PDt'))),
       ind + SET('AS_MR', '(%s %s %s %s 1.5)' % (K('FInterpTo'), S('AS_MR'), HF('hand_r'), S('GR_PDt')))]
for side, var, m, b, a, bb, ph in (('L', 'AT_X', 'AS_ML', 'hand_l', '1.9', '0.71', '0.0'), ('R', 'ATR_X', 'AS_MR', 'hand_r', '1.7', '0.53', '1.3')):
    blk.append(ind + SET(var, '(* %s (- %s (* (* %s (- %s %s)) (+ 1.0 (* %s %s)))))' % (S('AS_W'), S('AS_Bias'), S('AS_K'), HF(b), S(m), S('AS_N'), VAR(a, bb, ph))))
edits.append({'oldString': x, 'newString': NL.join(blk) + NL + x})
for s_ in ('L', 'R'):
    a = [i for i, x in enumerate(L) if x.strip().startswith('(set ' + BQ + 'self.CA_' + s_ + BQ + ' ')]; assert len(a) == 1
    x = L[a[0]]; o = '(* (* (- %s %s) %s) %s)' % (S('CA_Tgt'), S('CA_C' + s_), S('CA_K'), S('CA_On')); assert x.count(o) == 2, x.count(o)
    edits.append({'oldString': x, 'newString': x.replace(o, '(* %s (%s %s 250.0 450.0 1.0 %s))' % (o, K('MapRangeClamped'), SP, S('CA_RunK')))})
r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rv['revision'], 'scope': '', 'edits': edits})
print('RUNSWING', 'ok' if not (isinstance(r2, dict) and r2.get('isError')) else str(r2)[:2500], str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:200])

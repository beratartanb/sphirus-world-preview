# m_runarm18_mcp.py (MCP, in-memory): round 18 run-arm carriage (user 2026-11-29: "yürüme tempolu ve deparda kollar çok fazla arkaya
# yukarı sert kalkıyor ve kalça içinden geçiyor"). Measured a17 (armcmp18): the VISIBLE arm arc sits 6-12 cm behind the driver arc
# (posture clavicle retraction), the elbow rises 40-48 cm above the pelvis behind the body, hands pass 9-11 cm from the midline
# (inside the wider female hip). Corrector added at the ABP write (VI_ArmL/R = SM_ArmL/R + RA vector), weighted by run speed:
#  X (+ = back): -RA_Sh (re-centre the arc forward) - RA_K x back-reach beyond RA_B0..RA_B0+RA_B1 cm (compress only the far back end);
#  Y (abduction, same sign both sides = posture convention): RA_AY x hip proximity (lateral RA_L1 -> RA_L0 cm) x near/behind the hip.
# Smoothed per side (RA_S /s). All gains default 0 (no change) until tested.
import json, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'ClaudeUnreal_20261105')); import umcp; umcp.init()
umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
NL = chr(10); BQ = chr(96); PA = '/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player'; BP = PA + '.BP_HybridA_Player'
V = [('RA_W', 0), ('RA_XL', 0), ('RA_XR', 0), ('RA_YL', 0), ('RA_YR', 0), ('RA_Sh', 1), ('RA_K', 1), ('RA_B0', 1), ('RA_B1', 1), ('RA_AY', 1),
     ('RA_L0', 1), ('RA_L1', 1), ('RA_V0', 1), ('RA_V1', 1), ('RA_S', 1)]
have = json.dumps(T('BlueprintToolsets.BlueprintToolset.ListVariables', {'blueprint': {'refPath': BP}}))
for n, ed in V:
    if '"%s"' % n not in have:
        T('BlueprintToolsets.BlueprintToolset.AddVariable', {'blueprint': {'refPath': BP}, 'name': n, 'typeName': 'float'})
        if ed: T('BlueprintToolsets.BlueprintToolset.SetVariableInstanceEditable', {'blueprint': {'refPath': BP}, 'variableName': n, 'bInstanceEditable': True})
T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False})
def K(f): return BQ + 'KismetMathLibrary.' + f + BQ
def S(v): return '(' + BQ + 'self.' + v + BQ + ')'
def SET(v, e): return '(set ' + BQ + 'self.' + v + BQ + ' ' + e + ')'
DT = '(%s %s 0.004 0.05)' % (K('FClamp'), S('GR_PDt'))
GND = '(%sNavMovementComponent.IsMovingOnGround%s (%sself.CharacterMovement%s))' % (BQ, BQ, BQ, BQ)
MONT = '(%sAnimInstance.IsAnyMontagePlaying%s (%sSkeletalMeshComponent.GetAnimInstance%s (%sself.Mesh%s)))' % (BQ, BQ, BQ, BQ, BQ, BQ)
SP = '(%s (%sself.GetVelocity%s))' % (K('VSizeXY'), BQ, BQ)
def SOCK(b): return '(%sSceneComponent.GetSocketLocation%s (%sself.Manny%s) "%s")' % (BQ, BQ, BQ, BQ, b)
def REL(h): return '(- %s %s)' % (SOCK(h), SOCK('pelvis'))
FWD = '(%sself.GetActorForwardVector%s)' % (BQ, BQ); RGT = '(%sself.GetActorRightVector%s)' % (BQ, BQ)
def BACK(h): return '(* -1.0 (%s %s %s))' % (K('Dot_VectorVector'), REL(h), FWD)
def LAT(h): return '(%s (%s %s %s))' % (K('Abs'), K('Dot_VectorVector'), REL(h), RGT)
def MR(x, a, b, c, d): return '(%s %s %s %s %s %s)' % (K('MapRangeClamped'), x, a, b, c, d)
def read(): return T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': ''})['content']['returnValue']
rv = read(); L = rv['dsl'].split(NL)
if 'self.RA_XL' + BQ in rv['dsl']: print('RUNARM18 already'); sys.exit()
a = [x for x in L if x.strip().startswith(SET('SM_ArmL', '')[:-2] + ' ')]; assert len(a) == 1; a = a[0]; ind = a[:len(a) - len(a.lstrip())]
blk = [ind + SET('RA_W', '(%s %s (* (* (%s 1.0 0.0 (and %s (not %s))) %s) 1.0) %s 4.0)' % (K('FInterpTo'), S('RA_W'), K('SelectFloat'), GND, MONT, MR(SP, S('RA_V0'), S('RA_V1'), '0.0', '1.0'), DT))]
for s, h in (('L', 'hand_l'), ('R', 'hand_r')):
    bx = '(* %s (- (* -1.0 %s) (* %s %s)))' % (S('RA_W'), S('RA_Sh'), S('RA_K'), MR(BACK(h), S('RA_B0'), '(+ %s %s)' % (S('RA_B0'), S('RA_B1')), '0.0', '1.0'))
    by = '(* (* %s %s) (* %s %s))' % (S('RA_W'), S('RA_AY'), MR(LAT(h), S('RA_L1'), S('RA_L0'), '0.0', '1.0'), MR(BACK(h), '-14.0', '-4.0', '0.0', '1.0'))
    blk.append(ind + SET('RA_X' + s, '(%s %s %s %s %s)' % (K('FInterpTo'), S('RA_X' + s), bx, DT, S('RA_S'))))
    blk.append(ind + SET('RA_Y' + s, '(%s %s %s %s %s)' % (K('FInterpTo'), S('RA_Y' + s), by, DT, S('RA_S'))))
edits = [{'oldString': a, 'newString': NL.join(blk) + NL + a}]
for s in ('L', 'R'):
    w = [x for x in L if 'ABP_Sph_Body_GASP.VI_Arm' + s + BQ + ' (' + BQ + 'self.SM_Arm' + s + BQ + ')' in x]; assert len(w) == 1, (s, len(w)); w = w[0]
    edits.append({'oldString': w, 'newString': w.replace('(' + BQ + 'self.SM_Arm' + s + BQ + ')', '(+ %s (%s %s %s 0.0))' % (S('SM_Arm' + s), K('MakeVector'), S('RA_X' + s), S('RA_Y' + s)), 1)})
for e in edits: assert rv['dsl'].count(e['oldString']) == 1, e['oldString'][:80]
r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rv['revision'], 'scope': '', 'edits': edits})   # one batched edit (repeated 300 KB reads OOM-crashed the editor)
print('EDIT', 'ok' if not (isinstance(r2, dict) and r2.get('isError')) else str(r2)[:1200])
print('RUNARM18', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:200])
d = read()['dsl']; print('VERIFY', d.count('self.RA_XL' + BQ), d.count('self.RA_YR' + BQ), d.count('(+ (' + BQ + 'self.SM_ArmL' + BQ + ')'))

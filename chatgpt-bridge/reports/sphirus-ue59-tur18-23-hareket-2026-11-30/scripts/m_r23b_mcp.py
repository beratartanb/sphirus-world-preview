# m_r23b_mcp.py (MCP, in-memory; --vars first, then the edit): hand-hip guard v2 (d20s_crouch: the driver hand sits 6-19 cm away from the
# visible MetaHuman hand - arm posture layers + proportions - so a guard measured on the driver hand never fired, and the crouch target
# built on the driver hand pulled the visible hands INTO the hips).
#  - visible pre-IK hand estimate H = driver hand + actor-rotated calibration offset HG_C (learned while the hand IK is off);
#  - crouch pull on H (scaled by CR_A), then push out of the visible thigh segment (hip + HG_Up .. knee) when closer than HG_R;
#  - target HG_TL/TR feeds LedgeTL/TR whenever neither the ledge nor the wall touch owns the hand.
import json, sys, os
VARS = '--vars' in sys.argv; HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'ClaudeUnreal_20261105')); import umcp; umcp.init(); umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
NL = chr(10); BQ = chr(96); PA = '/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player'; BP = PA + '.BP_HybridA_Player'
if VARS:
    have = json.dumps(T('BlueprintToolsets.BlueprintToolset.ListVariables', {'blueprint': {'refPath': BP}}))
    for n, ty in (('HG_CL', 'Vector'), ('HG_CR', 'Vector'), ('HG_TL', 'Vector'), ('HG_TR', 'Vector'), ('HG_CalK', 'float')):
        if '"%s"' % n not in have:
            print(n, str(T('BlueprintToolsets.BlueprintToolset.AddVariable', {'blueprint': {'refPath': BP}, 'name': n, 'typeName': ty}))[:80])
            T('BlueprintToolsets.BlueprintToolset.SetVariableInstanceEditable', {'blueprint': {'refPath': BP}, 'variableName': n, 'bInstanceEditable': True})
    print('VARS', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:120]); sys.exit()
def K(f): return BQ + 'KismetMathLibrary.' + f + BQ
def S(v): return '(' + BQ + 'self.' + v + BQ + ')'
def SET(v, e): return '(set %sself.%s%s %s)' % (BQ, v, BQ, e)
def MV(x, y, z): return '(%s %s %s %s)' % (K('MakeVector'), x, y, z)
def SOCK(c, b): return '(%sSceneComponent.GetSocketLocation%s %s "%s")' % (BQ, BQ, S(c), b)
def DOT(a, b): return '(%s %s %s)' % (K('Dot_VectorVector'), a, b)
DT = '(%s %s 0.004 0.05)' % (K('FClamp'), S('GR_PDt')); ROT = '(%sself.K2_GetActorRotation%s)' % (BQ, BQ)
FWD = '(%sself.GetActorForwardVector%s)' % (BQ, BQ); RT = '(%sself.GetActorRightVector%s)' % (BQ, BQ)
rv = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': ''})['content']['returnValue']; d = rv['dsl']; L = d.split(NL)
if 'self.HG_TL' + BQ in d: print('R23B already'); sys.exit()
def one(pred, what):
    m = [i for i, x in enumerate(L) if pred(x)]; assert len(m) == 1, (what, len(m)); return m[0]
lt = {s: one(lambda x, s=s: x.strip().startswith('(set %s/Game/Sphirus/Player/GASP/ABP_Sph_Body_GASP.LedgeT%s%s ' % (BQ, s, BQ)), 'lt' + s) for s in ('L', 'R')}
hga = one(lambda x: x.strip().startswith(SET('HG_AL', '')[:-2]), 'hgal'); assert L[hga + 1].strip().startswith(SET('HG_AR', '')[:-2]) and lt['L'] == hga + 2, (hga, lt)
b = L[hga][:len(L[hga]) - len(L[hga].lstrip())]; new = []
for s, sg in (('L', '1.0'), ('R', '-1.0')):
    hs = s.lower(); HD = SOCK('Mesh', 'hand_' + hs); HV = SOCK('Manny', 'hand_' + hs)
    off = (S('HG_AL') if s == 'L' else S('HG_AR'))
    idle = '(and (and (< %s 0.01) (< %s 0.01)) (and (< %s 0.02) (< %s 0.03)))' % (S('HG_A' + s), S('CR_A'), S('LH_A' + s), S('EN_A' + s))
    new.append(b + SET('HG_C' + s, '(%s (%s %s (%s (- %s %s) %s) %s %s) %s %s)' % (K('SelectVector'), K('VInterpTo'), S('HG_C' + s), K('LessLess_VectorRotator'), HV, HD, ROT, DT, S('HG_CalK'), S('HG_C' + s), idle)))
    H = '(+ %s (%s %s %s))' % (HD, K('GreaterGreater_VectorRotator'), S('HG_C' + s), ROT)
    pull = '(%s (- %s %s) 0.0 %s)' % (K('FClamp'), DOT('(- %s %s)' % (HD, SOCK('Mesh', 'pelvis')), FWD), S('CR_Keep'), S('CR_Back'))
    HC = '(+ (- %s (* %s (* %s %s))) %s)' % (H, FWD, pull, S('CR_A'), MV('(* (.x %s) (* %s (* %s %s)))' % (RT, sg, S('CR_In'), S('CR_A')), '(* (.y %s) (* %s (* %s %s)))' % (RT, sg, S('CR_In'), S('CR_A')), '(* -1.0 (* %s %s))' % (S('CR_Dn'), S('CR_A'))))
    new.append(b + SET('HG_T' + s, HC))
    A = '(+ %s %s)' % (SOCK('Manny', 'thigh_' + hs), MV('0.0', '0.0', S('HG_Up'))); B = SOCK('Manny', 'calf_' + hs)
    V = '(- %s (%s %s %s %s))' % (S('HG_T' + s), K('FindClosestPointOnSegment'), S('HG_T' + s), A, B)
    DIR = '(%s (%s %s) (* %s (* -1.0 %s)) (> (%s %s) 0.5))' % (K('SelectVector'), K('Vector_Normal2D'), V, RT, sg, K('VSizeXY'), V)
    new.append(b + SET('HG_A' + s, '(%s %s (* %s (%s (%s %s) %s (+ %s 4.0) 1.0 0.0)) %s %s)' % (K('FInterpTo'), S('HG_A' + s), S('HG_On'), K('MapRangeClamped'), K('VSize'), V, S('HG_R'), S('HG_R'), DT, S('HG_Rate'))))
    new.append(b + SET('HG_T' + s, '(+ %s (* %s (* (%s 0.0 (- %s (%s %s))) %s)))' % (S('HG_T' + s), DIR, K('FMax'), S('HG_R'), K('VSize'), V, S('HG_K'))))
edits = [{'oldString': L[hga] + NL + L[hga + 1], 'newString': NL.join(new)}]
for s in ('L', 'R'):
    ln = L[lt[s]]; pre = '(set %s/Game/Sphirus/Player/GASP/ABP_Sph_Body_GASP.LedgeT%s%s ' % (BQ, s, BQ); ib = ln[:len(ln) - len(ln.lstrip())]
    assert ln.rstrip().endswith(' _asabp_sph_body_gasp)')
    nl = ib + pre + '(%s %s (%s %s %s (> %s 0.03)) (> %s 0.02)) _asabp_sph_body_gasp)' % (K('SelectVector'), S('LH_T' + s), K('SelectVector'), S('EN_T' + s), S('HG_T' + s), S('EN_A' + s), S('LH_A' + s))
    if s == 'L': edits[0]['oldString'] += NL + ln; edits[0]['newString'] += NL + nl
    else: edits.append({'oldString': ln, 'newString': nl})
for e in edits: assert d.count(e['oldString']) == 1, e['oldString'][:100]
r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rv['revision'], 'scope': '', 'edits': edits})
print('EDIT', len(edits), 'ok' if not (isinstance(r2, dict) and r2.get('isError')) else str(r2)[:2500])
print('R23B', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:400])

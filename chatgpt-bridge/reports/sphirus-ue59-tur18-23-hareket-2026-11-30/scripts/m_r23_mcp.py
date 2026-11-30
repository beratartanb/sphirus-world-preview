# m_r23_mcp.py (MCP, in-memory; --vars first, then the edit; --offline dry-runs on Saved/UE59Work/r23/pawn_dsl.txt): round 23 (2026-11-30).
#  1 STRIDE (user: shorter, calmer, more attractive walk). The walk database plays M_Neutral_Walk_Loop_F (q_walk23: 200 cm/s, 99 cm steps,
#    121 steps/min; a woman's walk is ~65-75 cm at ~110-120/min). Motion Matching meets a lower capsule speed with play rate (floor 0.85),
#    so the stride never shrinks. Stride warping on the visible feet: each foot target's fore-aft offset from the driver pelvis is scaled
#    by SL_S = clamp(speed / SL_Ref, SL_Min, 1) (SL_Ref = clip foot speed at the play-rate floor) while walking (x FM_IKW) - the stance
#    foot then moves with the ground (no slide) and the step is v / cadence.
#  2 HAND-HIP GUARD (arms through the hip on landings, stand-up from crouch, stairs, run swing). Every frame each driver hand is tested
#    against the visible thigh segment (hip + HG_Up .. knee); inside HG_R the hand IK (LedgeT/A, shared with the crouch pose) pushes the
#    hand out along the thigh-to-hand direction; weight ramps over HG_R..HG_R+4 cm. Ledge / wall-touch hands keep priority.
import json, sys, os
OFF = '--offline' in sys.argv; VARS = '--vars' in sys.argv; HERE = os.path.dirname(os.path.abspath(__file__))
if not OFF:
    sys.path.insert(0, os.path.join(HERE, '..', 'ClaudeUnreal_20261105')); import umcp; umcp.init(); umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
NL = chr(10); BQ = chr(96); PA = '/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player'; BP = PA + '.BP_HybridA_Player'
NEWF = ['SL_On', 'SL_Ref', 'SL_Min', 'SL_S', 'HG_On', 'HG_R', 'HG_Up', 'HG_K', 'HG_Rate', 'HG_AL', 'HG_AR']
if VARS:
    have = json.dumps(T('BlueprintToolsets.BlueprintToolset.ListVariables', {'blueprint': {'refPath': BP}}))
    for n in NEWF:
        if '"%s"' % n not in have:
            T('BlueprintToolsets.BlueprintToolset.AddVariable', {'blueprint': {'refPath': BP}, 'name': n, 'typeName': 'float'})
            T('BlueprintToolsets.BlueprintToolset.SetVariableInstanceEditable', {'blueprint': {'refPath': BP}, 'variableName': n, 'bInstanceEditable': True})
    print('VARS', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:120]); sys.exit()
def K(f): return BQ + 'KismetMathLibrary.' + f + BQ
def S(v): return '(' + BQ + 'self.' + v + BQ + ')'
def SET(v, e): return '(set %sself.%s%s %s)' % (BQ, v, BQ, e)
def SEL(a, b, c): return '(%s %s %s %s)' % (K('SelectFloat'), a, b, c)
def MV(x, y, z): return '(%s %s %s %s)' % (K('MakeVector'), x, y, z)
def SOCK(c, b): return '(%sSceneComponent.GetSocketLocation%s %s "%s")' % (BQ, BQ, S(c), b)
def DOT(a, b): return '(%s %s %s)' % (K('Dot_VectorVector'), a, b)
VEL = '(%sself.GetVelocity%s)' % (BQ, BQ); SP = '(%s %s)' % (K('VSizeXY'), VEL); DT = '(%s %s 0.004 0.05)' % (K('FClamp'), S('GR_PDt'))
FWD = '(%sself.GetActorForwardVector%s self)' % (BQ, BQ); RT = '(%sself.GetActorRightVector%s)' % (BQ, BQ)
rv = {'dsl': open(os.path.join(HERE, '..', '..', 'Saved', 'UE59Work', 'r23', 'pawn_dsl.txt'), encoding='utf8').read(), 'revision': ''} if OFF else T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': ''})['content']['returnValue']
d = rv['dsl']; L = d.split(NL)
if 'self.SL_S' + BQ in d: print('R23 already'); sys.exit()
E = {}
def idx(pred, what, n=1):
    m = [i for i, x in enumerate(L) if pred(x)]; assert len(m) == n, (what, len(m)); return m if n > 1 else m[0]
def ind(i): return L[i][:len(L[i]) - len(L[i].lstrip())]
# 1 stride warping on the foot targets
PEL = SOCK('Mesh', 'pelvis')
for s, rvn in (('R', '_returnvalue_3'), ('L', '_returnvalue_5')):
    i = idx(lambda x: x.strip().startswith('(set %s/Game/Sphirus/Player/GASP/ABP_Sph_Body_GASP.FootT%s%s ' % (BQ, s, BQ)), 'ft' + s)
    old = '(+ (+ %s (+ ' % rvn; assert L[i].count(old) == 1, L[i][:160]
    warped = '(- %s (* %s (* %s (- 1.0 %s))))' % (rvn, FWD, DOT('(- %s %s)' % (rvn, PEL), FWD), S('SL_S'))
    E[i] = L[i].replace(old, '(+ (+ %s (+ ' % warped)
    if s == 'R':
        tgt = '(%s 1.0 (%s (/ %s (%s %s 1.0)) %s 1.0) (* %s %s))' % (K('Lerp'), K('FClamp'), SP, K('FMax'), S('SL_Ref'), S('SL_Min'), S('SL_On'), S('FM_IKW'))
        E[i] = ind(i) + SET('SL_S', '(%s %s %s %s 6.0)' % (K('FInterpTo'), S('SL_S'), tgt, DT)) + NL + E[i]
# 2 hand-hip guard
lt = idx(lambda x: x.strip().startswith('(set %s/Game/Sphirus/Player/GASP/ABP_Sph_Body_GASP.LedgeTL%s ' % (BQ, BQ)), 'ltL')
b = ind(lt); pre = []
for s, sg in (('l', '1.0'), ('r', '-1.0')):
    H = SOCK('Mesh', 'hand_' + s); A = '(+ %s %s)' % (SOCK('Manny', 'thigh_' + s), MV('0.0', '0.0', S('HG_Up'))); B = SOCK('Manny', 'calf_' + s)
    C = '(%s %s %s %s)' % (K('FindClosestPointOnSegment'), H, A, B)
    dist = '(%s (- %s %s))' % (K('VSize'), H, C)
    pre.append(b + SET('HG_A' + s.upper(), '(%s %s (* %s (%s %s %s (+ %s 4.0) 1.0 0.0)) %s %s)' % (K('FInterpTo'), S('HG_A' + s.upper()), S('HG_On'), K('MapRangeClamped'), dist, S('HG_R'), S('HG_R'), DT, S('HG_Rate'))))
for s, sg in (('L', '1.0'), ('R', '-1.0')):
    i = idx(lambda x: x.strip().startswith('(set %s/Game/Sphirus/Player/GASP/ABP_Sph_Body_GASP.LedgeT%s%s ' % (BQ, s, BQ)), 'lt' + s)
    hs = s.lower(); H = SOCK('Mesh', 'hand_' + hs); A = '(+ %s %s)' % (SOCK('Manny', 'thigh_' + hs), MV('0.0', '0.0', S('HG_Up'))); B = SOCK('Manny', 'calf_' + hs)
    C = '(%s %s %s %s)' % (K('FindClosestPointOnSegment'), H, A, B); V = '(- %s %s)' % (H, C)
    DIR = '(%s (%s (%s %s) 0.5) (%s %s) (* %s (* -1.0 %s)))' % (K('SelectVector'), '>', K('VSizeXY'), V, K('Vector_Normal2D'), V, RT, sg) if False else \
          '(%s (%s %s) (* %s (* -1.0 %s)) (> (%s %s) 0.5))' % (K('SelectVector'), K('Vector_Normal2D'), V, RT, sg, K('VSizeXY'), V)
    push = '(* %s (* (%s 0.0 (- %s (%s %s))) %s))' % (DIR, K('FMax'), S('HG_R'), K('VSize'), V, S('HG_K'))
    x0 = '(- %s (* (%sself.GetActorForwardVector%s)' % (H, BQ, BQ); assert L[i].count(x0) == 1, (s, L[i][:200])
    p0 = L[i].index(x0); dep = 0
    for k in range(p0, len(L[i])):
        if L[i][k] == '(': dep += 1
        elif L[i][k] == ')':
            dep -= 1
            if dep == 0: break
    E[i] = L[i][:p0] + '(+ %s %s)' % (push, L[i][p0:k + 1]) + L[i][k + 1:]
    if s == 'L': E[i] = NL.join(pre) + NL + E[i]
    j = idx(lambda x: x.strip().startswith('(set %s/Game/Sphirus/Player/GASP/ABP_Sph_Body_GASP.LedgeA%s%s ' % (BQ, s, BQ)), 'la' + s)
    old = '(* %s %s)' % (S('CR_A'), S('CR_HA')); assert L[j].count(old) == 1
    E[j] = L[j].replace(old, '(%s (* %s %s) %s)' % (K('FMax'), S('CR_A'), S('CR_HA'), S('HG_A' + s)))
edits = []; used = set()
for i in sorted(E, reverse=True):
    if i in used: continue
    o, n, k = L[i], E[i], i
    while d.count(o) != 1:
        k -= 1; assert i - k < 6, (i, L[i][:100]); o = L[k] + NL + o; n = E.get(k, L[k]) + NL + n; used.add(k)
    edits.append({'oldString': o, 'newString': n})
edits.reverse()
if OFF:
    print('DRY', len(edits), [e['newString'].count('(') - e['newString'].count(')') - e['oldString'].count('(') + e['oldString'].count(')') for e in edits]); sys.exit()
r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rv['revision'], 'scope': '', 'edits': edits})
print('EDIT', len(edits), 'ok' if not (isinstance(r2, dict) and r2.get('isError')) else str(r2)[:3000])
print('R23', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:600])

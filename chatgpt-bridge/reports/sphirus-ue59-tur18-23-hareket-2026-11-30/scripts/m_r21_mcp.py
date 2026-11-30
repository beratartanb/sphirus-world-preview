# m_r21_mcp.py (MCP, in-memory; --vars first, then the edit; --offline dry-runs on Saved/UE59Work/r21/pawn_dsl.txt): round 21 (2026-11-30),
# user play review of round 20 with photos.
#  1 HANDS CUFFED BEHIND ON TOP: the hang hand-IK weight in climb state was 1 whenever the driver hand was less than LH_HW0 BELOW the top -
#    also when it was far ABOVE it (standing up on the wall) -> hands pulled back down to the edge behind her. Fades out 12..35 cm above.
#  2 TOUCH: contact graze reach (AC_Sph_Motion CtA) off while running (two close walls: hands grabbed at them); side touch off when the
#    wall is closer than EN_DMin (arm pushed into the waist).
#  3 JUMP WHILE DOWN: no jump / traversal while a contact state or a landing recovery is running.
#  4 LANDING DISTANCE: the stumble / heavy / roll clips carried her 3-4 m at clip speed ("bir mesafe koşuyor"). Root-motion translation
#    scale = real speed / clip speed, x LS_NoIn without input; reset when the recovery ends.
#  5 STEP SMOOTHING: stairs and small ledges move the capsule up in one frame (visible jitter p95 9.5 cm/frame^2 vs 2 on the flat). The
#    part of the capsule z change that is not explained by its velocity is absorbed by a decaying mesh offset (SZ_*).
#  6 WALK YAW BIAS: visible hip line -4.3 deg mean vs the actor (walk), -5.4 sprint -> FM_YawB constant on the pelvis yaw channel.
#  7 CLIMB ROUTES: MantleClimb (two-arm vault) only up to MC_HMax; higher walls go jump -> hang -> push-up; GASP run climb behind GC_On;
#    the stand-to-hang clip of the braced route = Unarmed jump_to_hang.
import json, sys, os
OFF = '--offline' in sys.argv; VARS = '--vars' in sys.argv; HERE = os.path.dirname(os.path.abspath(__file__))
if not OFF:
    sys.path.insert(0, os.path.join(HERE, '..', 'ClaudeUnreal_20261105')); import umcp; umcp.init(); umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
NL = chr(10); BQ = chr(96); PA = '/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player'; BP = PA + '.BP_HybridA_Player'
NEWF = ['EN_DMin', 'LS_NoIn', 'SZ_On', 'SZ_Off', 'SZ_Prev', 'SZ_PrevZ', 'SZ_K', 'SZ_Max', 'FM_YawB', 'MC_HMax', 'GC_On']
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
def MR(x, a, b, c, d): return '(%s %s %s %s %s %s)' % (K('MapRangeClamped'), x, a, b, c, d)
def SEL(a, b, c): return '(%s %s %s %s)' % (K('SelectFloat'), a, b, c)
def SOCK(c, b): return '(%sSceneComponent.GetSocketLocation%s %s "%s")' % (BQ, BQ, S(c), b)
CM = S('CharacterMovement'); LOC = '(%sself.K2_GetActorLocation%s)' % (BQ, BQ); VEL = '(%sself.GetVelocity%s)' % (BQ, BQ)
SP = '(%s %s)' % (K('VSizeXY'), VEL); DT = '(%s %s 0.004 0.05)' % (K('FClamp'), S('GR_PDt'))
GROUND = '(%sNavMovementComponent.IsMovingOnGround%s %s)' % (BQ, BQ, CM)
rv = {'dsl': open(os.path.join(HERE, '..', '..', 'Saved', 'UE59Work', 'r21', 'pawn_dsl.txt'), encoding='utf8').read(), 'revision': ''} if OFF else T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': ''})['content']['returnValue']
d = rv['dsl']; L = d.split(NL)
if 'self.SZ_Off' + BQ in d: print('R21 already'); sys.exit()
E = {}
def idx(pred, what, n=1):
    m = [i for i, x in enumerate(L) if pred(x)]; assert len(m) == n, (what, len(m)); return m if n > 1 else m[0]
def rep(i, a, b, cnt=1):
    s = E.get(i, L[i]); assert s.count(a) == cnt, (a[:90], s.count(a), cnt); E[i] = s.replace(a, b)
def ind(i): return L[i][:len(L[i]) - len(L[i].lstrip())]
# 1 hang hand weight above the top
for s in ('l', 'r'):
    i = idx(lambda x: x.strip().startswith('(set %sself.LH_A%s%s ' % (BQ, s.upper(), BQ)), 'lh' + s)
    hz = '(.z %s)' % SOCK('Mesh', 'middle_01_' + s)
    f0 = '(%s (- %s %s) %s %s 1.0)' % (K('MapRangeClamped'), S('GT_Top'), hz, S('LH_HW0'), S('LH_HW1'))
    rep(i, f0, '(* %s %s)' % (f0, MR('(- %s %s)' % (hz, S('GT_Top')), '12.0', '35.0', '1.0', '0.0')))
# 2 touch gates
i = idx(lambda x: 'AC_Sph_Motion.CtA' + BQ in x, 'cta'); rep(i, '(* %s (- 1.0 %s))' % (S('CT_ReachA'), S('EN_F')), '(* (* %s (- 1.0 %s)) %s)' % (S('CT_ReachA'), S('EN_F'), MR(SP, '160.0', '260.0', '1.0', '0.0')))
for s in ('L', 'R'):
    i = idx(lambda x: x.strip().startswith('(set %sself.EN_A%s%s ' % (BQ, s, BQ)), 'ena' + s)
    f0 = MR(S('EN_D' + s), S('EN_Reach'), '(- %s 10.0)' % S('EN_Reach'), '0.0', '1.0')
    rep(i, f0, '(* %s (%s %s 1.0 %s))' % (f0, K('Lerp'), MR(S('EN_D' + s), S('EN_DMin'), '(+ %s 8.0)' % S('EN_DMin'), '0.0', '1.0'), S('EN_F')))
# 3 no jump / traversal while down or recovering
old = '(and (< %s 0.5) (< %s 0.5))' % (S('FL_State'), S('LG_State'))
new = '(and (and (< %s 0.5) (and (== %s 0) (< %s 0.5))) (< %s 0.5))' % (S('FL_State'), S('CT_State'), S('LS_On'), S('LG_State'))
for i in idx(lambda x: old in x and (S('TR_On') in x or S('TR_Fail') in x) and x.strip().startswith('(if (and (and (and (not (%sself.GR_Load2H%s))' % (BQ, BQ)), 'jumpgate', 2): rep(i, old, new)
# 4 landing root-motion scale
i = idx(lambda x: x.strip().startswith('(set %sself.LS_DurC%s ' % (BQ, BQ)), 'lsdur')
pre = '(set %sself.LS_DurC%s ' % (BQ, BQ); body = L[i].strip()[len(pre):-1]
# (SetAnimRootMotionTranslationScale is not Blueprint-callable here) -> the recovery is cut short instead: x LS_NoIn without input,
# x 0.6..1 by the landing speed 150..430
E[i] = ind(i) + SET('LS_DurC', '(* %s (* %s %s))' % (body, SEL('1.0', S('LS_NoIn'), '(> (%s %s) 0.1)' % (K('VSize'), S('GR_RawIn'))), MR(SP, '150.0', '430.0', '0.6', '1.0')))
# 5 step smoothing + 6 yaw bias
a = idx(lambda x: x.strip() == SET('LG_Cool', '(- %s DeltaSeconds)' % S('LG_Cool')), 'tickanchor'); b = ind(a)
POP = '(- (- (.z %s) %s) (* (.z %s) DeltaSeconds))' % (LOC, S('SZ_PrevZ'), VEL)
COND = '(and (and (> %s 0.5) %s) (and (and (> (%s %s) 2.0) (< (%s %s) %s)) (and (< %s 0.5) (< %s 0.5))))' % (S('SZ_On'), GROUND, K('Abs'), POP, K('Abs'), POP, S('SZ_Max'), S('LG_State'), S('MC_St'))
E[a] = NL.join([b + SET('SZ_Prev', S('SZ_Off')),
                b + SET('SZ_Off', '(%s (%s (+ %s %s) 0.0 DeltaSeconds %s) (* -1.0 %s) %s)' % (K('FClamp'), K('FInterpTo'), S('SZ_Off'), SEL('(* -1.0 %s)' % POP, '0.0', COND), S('SZ_K'), S('SZ_Max'), S('SZ_Max'))),
                b + SET('SZ_PrevZ', '(.z %s)' % LOC),
                b + '(%sSceneComponent.K2_AddRelativeLocation%s %s (%s 0.0 0.0 (- %s %s)) false true)' % (BQ, BQ, S('Mesh'), K('MakeVector'), S('SZ_Off'), S('SZ_Prev')), L[a]])
i = idx(lambda x: x.strip().startswith('(set %sself.SM_PPelvis%s ' % (BQ, BQ)), 'ppelvis')
y0 = '(* %s (* %s %s))' % (S('FM_Yaw'), S('FM_F'), S('FM_W')); rep(i, y0, '(+ %s %s)' % (y0, S('FM_YawB')))
# 7 climb routes
i = idx(lambda x: x.strip().startswith('(if (and (and (and (== %s 4.0) (> %s 0.5)) (< %s %s))' % (S('TR_Kind'), S('MC_On'), S('GT_Dist'), S('BR_DMax'))), 'mcs')
rep(i, '(== %s 4.0) (> %s 0.5))' % (S('TR_Kind'), S('MC_On')), '(== %s 4.0) (and (> %s 0.5) (< %s %s)))' % (S('TR_Kind'), S('MC_On'), S('GT_H'), S('MC_HMax')))
i = idx(lambda x: x.strip() == '(if (== %s 4.0)' % S('TR_Kind'), 'gasp4'); E[i] = ind(i) + '(if (and (== %s 4.0) (> %s 0.5))' % (S('TR_Kind'), S('GC_On'))
i = idx(lambda x: 'SphL_AS_Ledge_Braced_StandToBracedIdle.SphL_AS_Ledge_Braced_StandToBracedIdle' in x, 'brclip')
rep(i, '/Game/Sphirus/Player/Anim/Ledge/SphL_AS_Ledge_Braced_StandToBracedIdle.SphL_AS_Ledge_Braced_StandToBracedIdle', '/Game/Sphirus/Player/Anim/Unarmed/SphU_stand_idle_jump_to_hang.SphU_stand_idle_jump_to_hang')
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
print('R21', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:600])

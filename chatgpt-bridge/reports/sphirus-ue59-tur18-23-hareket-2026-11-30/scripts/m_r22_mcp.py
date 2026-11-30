# m_r22_mcp.py (MCP, in-memory; --vars first, then the edit; --offline dry-runs on Saved/UE59Work/r22/pawn_dsl.txt): round 22 (2026-11-30),
# the items left open after round 21.
#  1 CROUCH HANDS (user photo: hands held far forward while crouched; left hand 29 cm ahead of the pelvis). The posture inputs (VI_Arm) do
#    nothing while crouched, so the hand IK that already exists (LedgeTL/TR world targets) pulls the hands back toward the body: target =
#    driver hand - forward x CR_Back - up x CR_Dn + toward the body x CR_In, weight CR_A x CR_HA, only when neither a ledge nor a wall
#    touch uses the hand.
#  2 LANDING TRUNK: the low-pass correction reached the spine through two more lags (LD_E 12 1/s, then the spine interp) and missed the
#    0.1 s fold / unfold -> LD_E follows at LD_EK.
#  3 STAIRS STUMBLE: sprinting into steps (first step pop above SZ_Min at more than ST_V) plays the catch-step stumble once (cooldown).
import json, sys, os
OFF = '--offline' in sys.argv; VARS = '--vars' in sys.argv; HERE = os.path.dirname(os.path.abspath(__file__))
if not OFF:
    sys.path.insert(0, os.path.join(HERE, '..', 'ClaudeUnreal_20261105')); import umcp; umcp.init(); umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
NL = chr(10); BQ = chr(96); PA = '/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player'; BP = PA + '.BP_HybridA_Player'
NEWF = ['CR_Back', 'CR_Dn', 'CR_In', 'CR_HA', 'LD_EK', 'ST_On', 'ST_V', 'ST_Cool', 'ST_Dur']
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
def SOCK(c, b): return '(%sSceneComponent.GetSocketLocation%s %s "%s")' % (BQ, BQ, S(c), b)
CM = S('CharacterMovement'); VEL = '(%sself.GetVelocity%s)' % (BQ, BQ); SP = '(%s %s)' % (K('VSizeXY'), VEL)
FWD = '(%sself.GetActorForwardVector%s)' % (BQ, BQ); RT = '(%sself.GetActorRightVector%s)' % (BQ, BQ)
ANI = '(%sSkeletalMeshComponent.GetAnimInstance%s %s)' % (BQ, BQ, S('Mesh'))
rv = {'dsl': open(os.path.join(HERE, '..', '..', 'Saved', 'UE59Work', 'r22', 'pawn_dsl.txt'), encoding='utf8').read(), 'revision': ''} if OFF else T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': ''})['content']['returnValue']
d = rv['dsl']; L = d.split(NL)
if 'self.CR_Back' + BQ in d: print('R22 already'); sys.exit()
E = {}
def idx(pred, what, n=1):
    m = [i for i, x in enumerate(L) if pred(x)]; assert len(m) == n, (what, len(m)); return m if n > 1 else m[0]
def ind(i): return L[i][:len(L[i]) - len(L[i].lstrip())]
# 1 crouch hand IK
for s, sg in (('L', '1.0'), ('R', '-1.0')):
    i = idx(lambda x: x.strip().startswith('(set %s/Game/Sphirus/Player/GASP/ABP_Sph_Body_GASP.LedgeT%s%s ' % (BQ, s, BQ)), 'lt' + s)
    old = '(%s %s %s (> %s 0.02))' % (K('SelectVector'), S('LH_T' + s), S('EN_T' + s), S('LH_A' + s)); assert L[i].count(old) == 1, L[i][:200]
    crt = '(+ (+ (- %s (* %s %s)) (* %s (* %s %s))) (%s 0.0 0.0 (* -1.0 %s)))' % (SOCK('Mesh', 'hand_' + s.lower()), FWD, S('CR_Back'), RT, sg, S('CR_In'), K('MakeVector'), S('CR_Dn'))
    E[i] = L[i].replace(old, '(%s %s (%s %s %s (> %s 0.03)) (> %s 0.02))' % (K('SelectVector'), S('LH_T' + s), K('SelectVector'), S('EN_T' + s), crt, S('EN_A' + s), S('LH_A' + s)))
    i = idx(lambda x: x.strip().startswith('(set %s/Game/Sphirus/Player/GASP/ABP_Sph_Body_GASP.LedgeA%s%s ' % (BQ, s, BQ)), 'la' + s)
    old = SEL(S('EN_A' + s), '0.0', '(< %s 0.02)' % S('LH_A' + s)); assert L[i].count(old) == 1, L[i][:200]
    E[i] = L[i].replace(old, SEL('(%s %s %s)' % (K('FMax'), S('EN_A' + s), SEL('(* %s %s)' % (S('CR_A'), S('CR_HA')), '0.0', '(< %s 0.03)' % S('EN_A' + s))), '0.0', '(< %s 0.02)' % S('LH_A' + s)))
# 2 landing trunk follow rate
i = idx(lambda x: x.strip().startswith('(set %sself.LD_E%s ' % (BQ, BQ)), 'lde'); tail = ' %s 12.0))' % S('GR_PDt'); assert L[i].rstrip().endswith(tail), L[i][-60:]
E[i] = L[i].rstrip()[:-len(tail)] + ' %s %s))' % (S('GR_PDt'), S('LD_EK'))
# 3 stairs stumble (in the post-move handler, after the step smoothing lines)
i = idx(lambda x: x.strip() == SET('SZ_PrevZ', '(.z (%sself.K2_GetActorLocation%s))' % (BQ, BQ)), 'szprevz'); b = ind(i)
z = idx(lambda x: x.strip().startswith('(set %sself.SZ_Off%s ' % (BQ, BQ)), 'szoff')
p0 = L[z].index('(- (- (.z (%sself.K2_GetActorLocation%s)) %s)' % (BQ, BQ, S('SZ_PrevZ'))); dep = 0
for k in range(p0, len(L[z])):
    if L[z][k] == '(': dep += 1
    elif L[z][k] == ')':
        dep -= 1
        if dep == 0: break
POP = L[z][p0:k + 1]
JUMP = '/Game/Characters/UEFN_Mannequin/Animations/Jump/M_Neutral_Jump_F_Land_Stumble_Lfoot'
cond = '(and (and (> %s 0.5) (> %s %s)) (and (and (> %s %s) (<= %s 0.0)) (and (%sNavMovementComponent.IsMovingOnGround%s %s) (and (== %s 0) (and (< %s 0.5) (not (%sAnimInstance.IsAnyMontagePlaying%s %s)))))))' % (
    S('ST_On'), POP, S('SZ_Min'), SP, S('ST_V'), S('ST_Cool'), BQ, BQ, CM, S('CT_State'), S('LS_On'), BQ, BQ, ANI)
st = [b + SET('ST_Cool', '(- %s DeltaSeconds)' % S('ST_Cool')),
      b + '(if ' + cond,
      b + '  ' + SET('ST_Cool', '4.0'), b + '  ' + SET('LS_T', '0.0'), b + '  ' + SET('LS_On', '1.0'), b + '  ' + SET('LS_Rate', '1.0'), b + '  ' + SET('LS_DurC', S('ST_Dur')),
      b + '  (%sAnimInstance.PlaySlotAnimationAsDynamicMontage%s %s "%s.%s" "DefaultSlot" 0.12 0.35 1.0 1 -1.0 %s))' % (BQ, BQ, ANI, JUMP, JUMP.split('/')[-1], S('LS_Start'))]
E[i] = NL.join(st) + NL + L[i]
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
print('R22', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:600])

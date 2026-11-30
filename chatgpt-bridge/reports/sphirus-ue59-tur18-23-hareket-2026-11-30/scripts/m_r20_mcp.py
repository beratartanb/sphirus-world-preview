# m_r20_mcp.py (MCP, in-memory, ONE read + ONE batched edit right after a relaunch; --offline dry-runs on Saved/UE59Work/r20/pawn_dsl.txt;
# --vars adds the variables only - run it first, then run again for the edit): round 20 (2026-11-30) user review of round 19.
# Diagnosis battery d20a_* (Saved/UE59Work/r20, body20.py / st20.py / land20.py):
#  A KNEEL  a level-3 torso bump retreated and knelt in place (am_Stand_Trans_KneeB). Now every bump >= level 2 is the standing bump
#           reaction (hands up, step back); no kneel from a bump.
#  B WALL STEP  wall run-up needed input into the wall (a standing jump at a 3 m wall did nothing) and showed the MantleClimb crouch
#           (trunk folded onto the wall). Now: no input needed (only not pulling away), visible step = Unarmed jump pose (knee drive, both
#           arms reaching up), GT_* follow the wall so the hand / foot guards know the face.
#  C HANG   FreeHang clips are authored for an overhang (no wall): calves / feet up to 66 cm inside the wall, leg twisted over the top.
#           Unarmed wall-hang set instead: jump_to_hang_land (catch), hang_idle, hang_idle_passing_left/right (shimmy, 20 cm per cycle),
#           push_up (climb, clip ledge = hang root + 218).
#  D GUARDS foot IK target pushed out of the wall face (BF_TL/TR reuse) + closed-loop mesh push-out on knee penetration (WG_*) while
#           wall-stepping / hanging / climbing.
#  E TOUCH  side touch only inside a comfortable reach window (EN_RMin..EN_RMax from the shoulder, not behind); walking straight into a
#           wall with input held -> both palms on the wall at chest height (EN_F front mode, fingers up).
#  G LANDING smoothing: the visible trunk follows a low-pass of the driver trunk pitch for LD_Win s after touchdown (was 270-360 deg/s
#           snap upright); H tiers by impact speed: stumble < LS_VH <= deep heavy landing (hand toward the floor) < LS_VR <= landing roll.
#  I ARMS   hip-clearance servo gets a penetration term (strong only when the palm is closer than CA_Pen to the thigh).
import json, sys, os, re
OFF = '--offline' in sys.argv; VARS = '--vars' in sys.argv
HERE = os.path.dirname(os.path.abspath(__file__))
if not OFF:
    sys.path.insert(0, os.path.join(HERE, '..', 'ClaudeUnreal_20261105')); import umcp; umcp.init()
    umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
NL = chr(10); BQ = chr(96); PA = '/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player'; BP = PA + '.BP_HybridA_Player'
NEWF = ['WG_D', 'WG_Prev', 'WG_K', 'WG_Knee', 'WG_Off', 'WG_Max', 'WG_A', 'WR_Rate', 'EN_F', 'EN_FZ', 'EN_FReach', 'EN_RMax', 'EN_FK', 'LD_LPs', 'LD_SmK',
        'LS_VH', 'LS_VR', 'LS_DurH', 'LS_DurR', 'LS_DurS', 'LS_DurC', 'CA_Pen', 'CA_PenK', 'SH_Step', 'SH_Dur', 'LG_IdleT']
if VARS:
    have = json.dumps(T('BlueprintToolsets.BlueprintToolset.ListVariables', {'blueprint': {'refPath': BP}})); n0 = 0
    for n in NEWF:
        if '"%s"' % n not in have:
            T('BlueprintToolsets.BlueprintToolset.AddVariable', {'blueprint': {'refPath': BP}, 'name': n, 'typeName': 'float'})
            T('BlueprintToolsets.BlueprintToolset.SetVariableInstanceEditable', {'blueprint': {'refPath': BP}, 'variableName': n, 'bInstanceEditable': True}); n0 += 1
    print('VARS added', n0, str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:120]); sys.exit()
def K(f): return BQ + 'KismetMathLibrary.' + f + BQ
def S(v): return '(' + BQ + 'self.' + v + BQ + ')'
def SET(v, e): return '(set %sself.%s%s %s)' % (BQ, v, BQ, e)
def MR(x, a, b, c, d): return '(%s %s %s %s %s %s)' % (K('MapRangeClamped'), x, a, b, c, d)
def SEL(a, b, c): return '(%s %s %s %s)' % (K('SelectFloat'), a, b, c)
def MV(x, y, z): return '(%s %s %s %s)' % (K('MakeVector'), x, y, z)
def SOCK(c, b): return '(%sSceneComponent.GetSocketLocation%s %s "%s")' % (BQ, BQ, S(c), b)
def DOT(a, b): return '(%s %s %s)' % (K('Dot_VectorVector'), a, b)
CM = S('CharacterMovement'); LOC = '(%sself.K2_GetActorLocation%s)' % (BQ, BQ); FWD = '(%sself.GetActorForwardVector%s)' % (BQ, BQ)
SP = '(%s (%sself.GetVelocity%s))' % (K('VSizeXY'), BQ, BQ); DT = '(%s %s 0.004 0.05)' % (K('FClamp'), S('GR_PDt'))
ANI = '(%sSkeletalMeshComponent.GetAnimInstance%s %s)' % (BQ, BQ, S('Mesh'))
def PLAY(asset, bi, bo, rate, loops, start, ani=ANI): return '(%sAnimInstance.PlaySlotAnimationAsDynamicMontage%s %s "%s.%s" "DefaultSlot" %s %s %s %s -1.0 %s)' % (BQ, BQ, ani, asset, asset.split('/')[-1], bi, bo, rate, loops, start)
U = '/Game/Sphirus/Player/Anim/Unarmed/SphU_'; LEDGE = '/Game/Sphirus/Player/Anim/Ledge/SphL_AS_Ledge_FreeHang_'; JUMP = '/Game/Characters/UEFN_Mannequin/Animations/Jump/M_Neutral_Jump_F_Land_'
rv = {'dsl': open(os.path.join(HERE, '..', '..', 'Saved', 'UE59Work', 'r20', 'pawn_dsl.txt'), encoding='utf8').read(), 'revision': ''} if OFF else T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': ''})['content']['returnValue']
d = rv['dsl']; L = d.split(NL)
if 'self.WG_D' + BQ in d: print('R20 already'); sys.exit()
E = {}   # line index -> new text (all edits are whole-line replacements; several changes to one line merge)
def idx(pred, what, n=1):
    m = [i for i, x in enumerate(L) if pred(x)]; assert len(m) == n, (what, len(m)); return m if n > 1 else m[0]
def cur(i): return E.get(i, L[i])
def rep(i, a, b, cnt=1):
    s = cur(i); assert s.count(a) == cnt, (a[:90], s.count(a), cnt); E[i] = s.replace(a, b)
def ind(i): return L[i][:len(L[i]) - len(L[i].lstrip())]
# ---------- A kneel
i = idx(lambda x: x.strip() == SET('CT_Pend', '(%s 1 0 (== _returnvalue_64 3))' % K('SelectInt')), 'pend'); E[i] = ind(i) + SET('CT_Pend', '0')
j = i + 2; assert L[j].strip().startswith('(set %sself.CT_LockT%s (%s 30.0' % (BQ, BQ, K('SelectFloat'))), L[j][:80]
E[j] = ind(j) + SET('CT_LockT', SEL('(+ 0.45 (* 0.3 _fat))', '0.16', '(>= _returnvalue_64 2)'))
j = i + 3; assert L[j].strip().startswith('(set %sself.CT_CapT%s' % (BQ, BQ)); E[j] = ind(j) + SET('CT_CapT', SEL('1.2', '0.6', '(>= _returnvalue_64 2)'))
j = i + 4; assert L[j].strip() == '(if (!= _returnvalue_64 2)', L[j]; E[j] = ind(j) + '(if (< _returnvalue_64 2)'
j = idx(lambda x: x.strip() == '(if (== _returnvalue_64 2)', 'lvl2'); assert i < j < i + 8; E[j] = ind(j) + '(if (>= _returnvalue_64 2)'
# ---------- B wall step
w = idx(lambda x: x.strip().startswith('(set %sself.WR_Cnt%s (+ ' % (BQ, BQ)), 'wrcnt')
i = w - 4; assert 'GetLastMovementInputVector' in L[i] and L[i].rstrip().endswith('0.3))'), L[i][-60:]
E[i] = L[i].rstrip()[:-len('0.3))')] + '-0.2))'
OW1 = re.match(r'\s*\(bind \((_outhit_\w+) ', L[w - 5]).group(1); OW2 = re.match(r'\s*\(bind \((_outhit_\w+) ', L[w - 3]).group(1)
i = idx(lambda x: 'SphL_AS_Vault_MantleClimb' in x and '1.4 1 -1.0 0.3' in x, 'wrplay'); assert i == w + 3
tail = L[i].rstrip()[len(L[i].rstrip().rstrip(')')):]   # closing parens of the WR block after the play call
HITW = '(%sGameplayStatics.BreakHitResult%s %s)' % (BQ, BQ, OW1); HITT = '(%sGameplayStatics.BreakHitResult%s %s)' % (BQ, BQ, OW2)
b = ind(i)
E[i] = NL.join([b + SET('GT_P', '(%s.ImpactPoint%s %s)' % (BQ, BQ, HITW)),
                b + SET('GT_N', MV('(.x (%s.ImpactNormal%s %s))' % (BQ, BQ, HITW), '(.y (%s.ImpactNormal%s %s))' % (BQ, BQ, HITW), '0.0')),
                b + SET('GT_Top', '(.z (%s.ImpactPoint%s %s))' % (BQ, BQ, HITT)),
                b + SET('WG_A', '0.7'),
                b + PLAY(U + 'jump', '0.1', '0.25', S('WR_Rate'), '1', '0.1') + tail[1:]])
assert tail.startswith(')') and len(tail) >= 4, tail
# ---------- C hang clips
i = idx(lambda x: LEDGE + 'FallToFreeHangIdle' in x, 'catch'); rep(i, LEDGE + 'FallToFreeHangIdle.SphL_AS_Ledge_FreeHang_FallToFreeHangIdle" "DefaultSlot" 0.12 0.2 1.0 1 -1.0 0.0', U + 'stand_idle_jump_to_hang_land.SphU_stand_idle_jump_to_hang_land" "DefaultSlot" 0.1 0.25 1.0 1 -1.0 0.0')
for i in idx(lambda x: LEDGE + 'Idle.SphL_AS_Ledge_FreeHang_Idle' in x, 'idle', 2): rep(i, LEDGE + 'Idle.SphL_AS_Ledge_FreeHang_Idle', U + 'hang_idle.SphU_hang_idle')
i = idx(lambda x: x.strip() == '(if (and (< %s 1.5) (> %s 1.05))' % (S('LG_State'), S('LG_T')), 'idleT'); rep(i, '1.05))', S('LG_IdleT') + '))')
i = idx(lambda x: LEDGE + 'MoveRight' in x, 'shr'); rep(i, LEDGE + 'MoveRight.SphL_AS_Ledge_FreeHang_MoveRight', U + 'hang_idle_passing_right.SphU_hang_idle_passing_right')
i = idx(lambda x: LEDGE + 'MoveLeft' in x, 'shl'); rep(i, LEDGE + 'MoveLeft.SphL_AS_Ledge_FreeHang_MoveLeft', U + 'hang_idle_passing_left.SphU_hang_idle_passing_left')
i = idx(lambda x: x.strip().startswith('(bind (_outhit_') and ' 70.0)' in x and 'LG_S2' in x, 'shtrace'); assert L[i].count(' 70.0)') == 2, L[i].count(' 70.0)'); E[i] = L[i].replace(' 70.0)', ' %s)' % S('SH_Step'))
i = idx(lambda x: x.strip() == SET('LG_ShT', '1.25') + ')))' or x.strip() == SET('LG_ShT', '1.25') + '))', 'shT'); rep(i, SET('LG_ShT', '1.25'), SET('LG_ShT', S('SH_Dur')))
i = idx(lambda x: LEDGE + 'Mantle.SphL_AS_Ledge_FreeHang_Mantle' in x, 'climb'); rep(i, LEDGE + 'Mantle.SphL_AS_Ledge_FreeHang_Mantle', U + 'push_up.SphU_push_up')
i = idx(lambda x: x.strip().startswith('(set %sself.LG_EndT%s (/ 1.8 ' % (BQ, BQ)), 'endT'); rep(i, '(/ 1.8 ', '(/ 2.15 ')
# ---------- D guards: foot target out of the wall + mesh push-out
N2 = MV('(.x %s)' % S('GT_N'), '(.y %s)' % S('GT_N'), '0.0'); P2 = MV('(.x %s)' % S('GT_P'), '(.y %s)' % S('GT_P'), '0.0')
GUARD = '(or (or (> %s 0.5) (> %s 0.5)) (> %s 0.0))' % (S('LG_State'), S('MC_St'), S('WR_T'))
for s in ('l', 'r'):
    i = idx(lambda x: x.strip().startswith('(set %sself.BF_T%s%s ' % (BQ, s.upper(), BQ)), 'bf' + s)
    F = SOCK('Mesh', 'foot_' + s); dist = DOT('(- %s %s)' % (MV('(.x %s)' % F, '(.y %s)' % F, '0.0'), P2), N2)
    gt = '(+ %s (* %s (%s 0.0 (- %s %s))))' % (F, N2, K('FMax'), S('WG_Off'), dist)
    old = L[i].strip()[len('(set %sself.BF_T%s%s ' % (BQ, s.upper(), BQ)):-1]
    E[i] = ind(i) + SET('BF_T' + s.upper(), '(%s %s %s (%sself.BR_Route%s))' % (K('SelectVector'), old, gt, BQ, BQ))
i = idx(lambda x: x.strip().startswith('(set %sself.BF_A%s ' % (BQ, BQ)), 'bfa')
oldc = '(and (%sself.BR_Route%s) ' % (BQ, BQ); assert L[i].count(oldc) == 1
gcond = '(and (and %s (not (%sself.BR_Route%s))) (< (.z %s) (- %s 4.0)))' % (GUARD, BQ, BQ, SOCK('Mesh', 'pelvis'), S('GT_Top'))
E[i] = L[i].replace(oldc, '(or %s (and (%sself.BR_Route%s) ' % (gcond, BQ, BQ), 1)
# close the added (or ...: the BR condition "(and BR (or ...))" ends right before " (GR_PDt) (BF_K)))"
endm = ')) %s %s))' % (S('GR_PDt'), S('BF_K')); assert E[i].rstrip().endswith(endm), E[i][-120:]
E[i] = E[i].rstrip()[:-len(endm)] + '))) %s %s))' % (S('GR_PDt'), S('BF_K'))
def pen(b): return SEL('(- %s %s)' % (S('WG_Knee'), DOT('(- %s %s)' % (MV('(.x %s)' % SOCK('Mesh', b), '(.y %s)' % SOCK('Mesh', b), '0.0'), P2), N2)), '-50.0', '(< (.z %s) (- %s 3.0))' % (SOCK('Mesh', b), S('GT_Top')))
PEN = '(%s (%s %s %s) (%s %s %s))' % (K('FMax'), K('FMax'), pen('calf_l'), pen('calf_r'), K('FMax'), pen('foot_l'), pen('foot_r'))
b = ind(i)
wg = [b + SET('WG_Prev', S('WG_D')),
      b + SET('WG_D', '(%s %s 0.0 %s)' % (K('FClamp'), SEL('(+ %s (%s (* (* %s %s) %s) -1.5 4.0))' % (S('WG_D'), K('FClamp'), PEN, S('WG_K'), DT), '(%s %s 0.0 %s 5.0)' % (K('FInterpTo'), S('WG_D'), DT), GUARD), S('WG_Max'))),
      b + '(%sSceneComponent.K2_AddRelativeLocation%s %s %s false true)' % (BQ, BQ, S('Mesh'), MV('(- %s %s)' % (S('WG_Prev'), S('WG_D')), '0.0', '0.0'))]
E[i] = E[i] + NL + NL.join(wg)
# ---------- E touch
FM = S('EN_F')
enl = [k for k, x in enumerate(L) if ('self.EN_Z' + BQ in x or 'self.EN_FwdK' + BQ in x)]
for k in enl:
    E[k] = cur(k).replace(S('EN_Z'), '(%s %s %s %s)' % (K('Lerp'), S('EN_Z'), S('EN_FZ'), FM)).replace(S('EN_FwdK'), '(%s %s 12.0 %s)' % (K('Lerp'), S('EN_FwdK'), FM))
assert len(enl) >= 4, len(enl)
for s, up in (('L', 'upperarm_l'), ('R', 'upperarm_r')):
    i = idx(lambda x: x.strip().startswith('(set %sself.EN_A%s%s ' % (BQ, s, BQ)), 'ena' + s)
    ARMD = '(%s (- %s %s))' % (K('VSize'), S('EN_T' + s), SOCK('Manny', up))
    rep(i, '(- %s 5.0) %s 0.0 1.0)' % (S('EN_RMin'), S('EN_RMin')), '(- (%s %s 22.0 %s) 5.0) (%s %s 22.0 %s) 0.0 1.0) %s' % (K('Lerp'), S('EN_RMin'), FM, K('Lerp'), S('EN_RMin'), FM, MR(ARMD, S('EN_RMax'), '(+ %s 6.0)' % S('EN_RMax'), '1.0', '0.0')))
    # the reach window product gains one factor: "(* window back)" -> "(* (* window rmax) back)"
    s0 = E[i]; a0 = '(* (%s %s (- (%s' % (K('MapRangeClamped'), ARMD, K('Lerp')); assert s0.count(a0) == 1, s0.count(a0)
    E[i] = s0.replace(a0, '(* (* (%s %s (- (%s' % (K('MapRangeClamped'), ARMD, K('Lerp')))
    m0 = MR(ARMD, S('EN_RMax'), '(+ %s 6.0)' % S('EN_RMax'), '1.0', '0.0'); assert E[i].count(m0) == 1
    E[i] = E[i].replace(m0, m0 + ')')
    i = idx(lambda x: x.strip().startswith('(set %sself.EN_P%s%s ' % (BQ, s, BQ)), 'enp' + s)
    a0 = '(%s (%s %s' % (K('FMax'), K('MapRangeClamped'), S('EN_D' + s)); assert L[i].count(a0) == 1
    tgt0 = L[i].index(a0); dep = 0
    for k in range(tgt0, len(L[i])):
        if L[i][k] == '(': dep += 1
        elif L[i][k] == ')':
            dep -= 1
            if dep == 0: break
    E[i] = L[i][:tgt0] + '(* %s (- 1.0 %s))' % (L[i][tgt0:k + 1], FM) + L[i][k + 1:]
    i = idx(lambda x: x.strip().startswith('(set %s/Game/Sphirus/Player/GASP/ABP_Sph_Body_GASP.Palm%s%s (' % (BQ, s, BQ)), 'palm' + s)
    ARM = '(- %s %s)' % (S('EN_T' + s), SOCK('Manny', up)); assert L[i].count(ARM) == 4, L[i].count(ARM)
    E[i] = L[i].replace(ARM, '(+ %s %s)' % (ARM, MV('0.0', '0.0', '(* 400.0 %s)' % FM)))
i = [k for k, x in enumerate(L) if x.strip().startswith('(bind (_outhit_') and 'SphereTraceSingle' in x and 'self.EN_SW' in x]; assert len(i) == 2, len(i); i = i[0]
CH = '(+ %s %s)' % (LOC, MV('0.0', '0.0', S('EN_FZ'))); HF = '(%sGameplayStatics.BreakHitResult%s _outhit_enf)' % (BQ, BQ)
INP = '(%sself.GetLastMovementInputVector%s)' % (BQ, BQ)
fcond = '(and (and _returnvalue_enf (< (%s (.z (%s.ImpactNormal%s %s))) 0.3)) (and (< %s -0.8) (and (> %s 0.3) (and (< %s 120.0) (and (%sNavMovementComponent.IsMovingOnGround%s %s) (< %s 0.5))))))' % (
    K('Abs'), BQ, BQ, HF, DOT('(%s.ImpactNormal%s %s)' % (BQ, BQ, HF), FWD), DOT(INP, FWD), SP, BQ, BQ, CM, S('LG_State'))
b = ind(i)
E[i] = NL.join([b + '(bind (_outhit_enf _returnvalue_enf) (%sKismetSystemLibrary.LineTraceSingle%s %s (+ %s (* %s %s))))' % (BQ, BQ, CH, CH, FWD, S('EN_FReach')),
                b + SET('EN_F', '(%s %s %s %s %s)' % (K('FInterpTo'), FM, SEL('1.0', '0.0', fcond), DT, S('EN_FK'))), cur(i)])
# ---------- G landing smoothing
i = idx(lambda x: x.strip().startswith('(set %sself.LD_E%s ' % (BQ, BQ)), 'lde')
old_t = '(%s 0.0 (* (- %s (+ %s' % (K('FMax'), S('LD_P'), S('LD_Cap')); t0 = L[i].index(old_t); dep = 0
for k in range(t0, len(L[i])):
    if L[i][k] == '(': dep += 1
    elif L[i][k] == ')':
        dep -= 1
        if dep == 0: break
new_t = '(* (- %s %s) %s)' % (S('LD_LPs'), S('LD_P'), MR(S('LD_T'), S('LD_Win'), '(+ %s 0.6)' % S('LD_Win'), '1.0', '0.0'))
b = ind(i)
E[i] = b + SET('LD_LPs', SEL(S('LD_P'), '(%s %s %s %s %s)' % (K('FInterpTo'), S('LD_LPs'), S('LD_P'), DT, S('LD_SmK')), '(< %s 0.04)' % S('LD_T'))) + NL + L[i][:t0] + new_t + L[i][k + 1:]
# ---------- H landing tiers
i = idx(lambda x: x.strip() == SET('LD_T', '10.0'), 'ldt10'); E[i] = ind(i) + SET('LD_T', '0.0')
VZ = '(* -1.0 (.z (%sself.GetVelocity%s)))' % (BQ, BQ)
i = idx(lambda x: x.strip().startswith('(set %sself.LS_Rate%s ' % (BQ, BQ)) and 'LS_ClipV' in x, 'lsrate')
E[i] = L[i] + NL + ind(i) + SET('LS_DurC', SEL(S('LS_DurR'), SEL(S('LS_DurH'), S('LS_DurS'), '(> %s %s)' % (VZ, S('LS_VH'))), '(> %s %s)' % (VZ, S('LS_VR'))))
for ft in ('L', 'R'):
    i = idx(lambda x: JUMP + 'Stumble_%sfoot' % ft in x and 'LS_Start' in x and 'self.Mesh' in x and 'LS_BIn' in x, 'stum' + ft)
    line = L[i]; b = ind(i); core = line.strip(); ce = core.index(S('LS_Start')) + len(S('LS_Start')) + 1; call = core[:ce]; close = core[ce:]
    assert call.startswith('(' + BQ + 'AnimInstance.PlaySlotAnimationAsDynamicMontage') and call.endswith('%s)' % S('LS_Start')), call[-60:]
    roll = call.replace(JUMP + 'Stumble_%sfoot.M_Neutral_Jump_F_Land_Stumble_%sfoot' % (ft, ft), '/Game/Sphirus/Player/Anim/Air/SphA_LandRoll_%s.SphA_LandRoll_%s' % (ft, ft))
    heavy = call.replace('Stumble_%sfoot.M_Neutral_Jump_F_Land_Stumble_%sfoot' % (ft, ft), 'Run_Heavy_%sfoot.M_Neutral_Jump_F_Land_Run_Heavy_%sfoot' % (ft, ft))
    E[i] = NL.join([b + '(if (> %s %s)' % (VZ, S('LS_VR')), b + '  ' + roll, b + '  (elif (> %s %s)' % (VZ, S('LS_VH')), b + '    ' + heavy, b + '    (else', b + '      ' + call + ')))' + close])
i = idx(lambda x: x.strip().startswith('(if (and (> %s 0.5) (> %s (/ %s ' % (S('LS_On'), S('LS_T'), S('LS_Dur'))), 'lsend'); rep(i, '(/ %s ' % S('LS_Dur'), '(/ %s ' % S('LS_DurC'))
# ---------- I arm penetration term
for s in ('L', 'R'):
    i = idx(lambda x: x.strip().startswith('(set %sself.CA_%s%s (%s' % (BQ, s, BQ, K('FInterpTo_Constant'))), 'ca' + s)
    a0 = '(- %s %s)' % (S('CA_Tgt'), S('CA_C' + s)); assert L[i].count(a0) == 2, L[i].count(a0)
    E[i] = L[i].replace(a0, '(+ %s (* %s (%s 0.0 (- %s %s))))' % (a0, S('CA_PenK'), K('FMax'), S('CA_Pen'), S('CA_C' + s)))
edits = []; used = set()
for i in sorted(E, reverse=True):
    if i in used: continue
    o, n, k = L[i], E[i], i
    while d.count(o) != 1:
        k -= 1; assert i - k < 4, (i, L[i][:100]); o = L[k] + NL + o; n = E.get(k, L[k]) + NL + n; used.add(k)
    edits.append({'oldString': o, 'newString': n})
edits.reverse()
for e in edits: assert d.count(e['oldString']) == 1, e['oldString'][:140]
if OFF:
    open(os.path.join(HERE, 'm_r20_dry.txt'), 'w', encoding='utf8').write((NL + '=====' + NL).join(e['newString'] for e in edits))
    bal = [e['newString'].count('(') - e['newString'].count(')') - (e['oldString'].count('(') - e['oldString'].count(')')) for e in edits]
    print('DRY', len(edits), 'paren delta per edit', bal); sys.exit()
r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rv['revision'], 'scope': '', 'edits': edits})
print('EDIT', len(edits), 'ok' if not (isinstance(r2, dict) and r2.get('isError')) else str(r2)[:3000])
print('R20', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:600])

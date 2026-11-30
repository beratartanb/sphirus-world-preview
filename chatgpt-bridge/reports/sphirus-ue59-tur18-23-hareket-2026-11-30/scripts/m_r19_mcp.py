# m_r19_mcp.py (MCP, in-memory, ONE read + ONE batched edit right after a relaunch on L_Sph_MoveTest): round 19 (2026-11-29) user brief
# "koşuda deparda aniden durunca kollar özellikle sol kol sert hareket yapıyor ve fazla açılıyor ... tek zıplayışta tutunamayacağı duvara
# bir iki adım tırmanıp tutunma eforu ... çarptığında olduğu yere çöküyor, çarptığı şeyin üzerine düşsün ... objelerin çok yakınındaysa
# zıplamıyor geçemiyor ... zıplamalarda her zaman tutunabilme özelliği açık olsun".
# Measured (r18_stopA): at a jog/sprint stop the clip's instantaneous upper-arm abduction PS_AbdL/R jumps to 48-57 deg (walk/idle p50
# 15-18) while the mean-abduction servo PS_DAL/R is rate-limited -> the hand flies 36-50 cm out. Close-range probes (r19_cj*): 100/160 cm
# boxes 9 cm ahead start the GASP run mantle (TR_Kind 3), which never lifts the capsule from a standstill; 230 cm works (own MantleClimb);
# 300 cm: plain jump, LG_Dist 21-32 never under the catch radius.
#  (A) ARM TRANSIENT CAP: PS_XAL/R -> -PS_XK x max(0, PS_Abd - cap), cap = MapRange(speed 150..550 -> PS_XCap0..PS_XCap1), FInterpTo PS_XS,
#      added to the abduction channel of SM_ArmL/R next to PS_DAL/R.
#  (B) CLOSE-RANGE STANDING TRAVERSAL: GT_Dist < JU_DMax and (speed < JU_MaxSp or a contact-driven try) -> GT_H JU_HMin..JU_HMax plays
#      SphL_AS_Vault_MantleJumpUp_1m (clip: face ~14 cm ahead, top 96 cm, lift 0.4..1.1 s, end 1.6 s) through the MantleClimb machinery
#      (MC_D world offset, flying, world-static ignored); TR_Kind 2/3 at close range above JU_HMax uses the MantleClimb. MC window and end
#      are variables now (MC_W0 / MC_W1 / MC_End) instead of 0.34 / 0.67 / 2.2.
#  (C) WALL RUN-UP: in the air (rising slower than WR_VzMin, input toward the wall, wall face within WR_DMax, top beyond the hang catch
#      but under WR_HMax above the feet) up to WR_N wall steps: velocity (-N x WR_Push, WR_Vz), the MantleClimb foot-on-wall / reach part
#      (from 0.3 s, rate 1.4) as the visible step, catch radius widened (TA_Assist). The normal ledge catch then takes the hang.
#  (D) CONTACT OVER: a chest/torso bump of level >= CT_OverL first tries the traversal (GR_TravTry with CT_OverTry -> close-range route);
#      if it starts, the bump / stagger / retreat-kneel reaction is skipped.
import json, sys, os
OFF = '--offline' in sys.argv
if not OFF:
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'ClaudeUnreal_20261105')); import umcp; umcp.init()
    umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
NL = chr(10); BQ = chr(96); PA = '/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player'; BP = PA + '.BP_HybridA_Player'
NEWF = ['PS_XAL', 'PS_XAR', 'PS_XK', 'PS_XCap0', 'PS_XCap1', 'PS_XS', 'JU_On', 'JU_DMax', 'JU_MaxSp', 'JU_HMin', 'JU_HMax', 'JU_Face', 'JU_Top',
        'JU_W0', 'JU_W1', 'JU_End', 'MC_W0', 'MC_W1', 'MC_End', 'WR_On', 'WR_N', 'WR_Vz', 'WR_VzMin', 'WR_DMax', 'WR_HMax', 'WR_Push', 'WR_Cnt',
        'WR_T', 'CT_OverOn', 'CT_OverL', 'SW_On', 'SW_V0', 'SW_V1', 'SW_Clip', 'SW_Act', 'SW_Drop', 'SW_ZCur', 'SW_ZPrev', 'SW_Buoy', 'SW_ZK', 'SW_DropI', 'SW_Rate']
NEWB = ['CT_OverTry', 'CT_OverGo']
have = '' if OFF else json.dumps(T('BlueprintToolsets.BlueprintToolset.ListVariables', {'blueprint': {'refPath': BP}}))
for n, ty in ([] if OFF else [(x, 'float') for x in NEWF] + [(x, 'bool') for x in NEWB]):
    if '"%s"' % n not in have:
        T('BlueprintToolsets.BlueprintToolset.AddVariable', {'blueprint': {'refPath': BP}, 'name': n, 'typeName': ty})
        T('BlueprintToolsets.BlueprintToolset.SetVariableInstanceEditable', {'blueprint': {'refPath': BP}, 'variableName': n, 'bInstanceEditable': True})
OFF or T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False})
def K(f): return BQ + 'KismetMathLibrary.' + f + BQ
def S(v): return '(' + BQ + 'self.' + v + BQ + ')'
CM = S('CharacterMovement'); SP = '(%s (%sself.GetVelocity%s))' % (K('VSizeXY'), BQ, BQ); LOC = '(%sself.K2_GetActorLocation%s)' % (BQ, BQ)
FWD = '(%sself.GetActorForwardVector%s)' % (BQ, BQ); DT = '(%s %s 0.004 0.05)' % (K('FClamp'), S('GR_PDt'))
rv = {'dsl': open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'Saved', 'UE59Work', 'r19', 'pawn_dsl.txt'), encoding='utf8').read(), 'revision': ''} if OFF else T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': ''})['content']['returnValue']; d = rv['dsl']; L = d.split(NL)
if 'self.PS_XAL' + BQ in d: print('R19 already'); sys.exit()
def one(pred, what):
    m = [x for x in L if pred(x)]; assert len(m) == 1, (what, len(m)); return m[0]
edits = []
# (A) arm transient cap
for s, dl in (('L', 'PS_DAL'), ('R', 'PS_DAR')):
    dec = one(lambda x: x.strip().startswith('(set %sself.%s%s (%s (%s) (%s' % (BQ, dl, BQ, K('SelectFloat'), BQ + 'self.' + dl + BQ, K('FInterpTo'))), 'dec' + s)
    cap = '(%s %s 150.0 550.0 %s %s)' % (K('MapRangeClamped'), SP, S('PS_XCap0'), S('PS_XCap1'))
    tgt = '(* -1.0 (* %s (%s 0.0 (- %s %s))))' % (S('PS_XK'), K('FMax'), S('PS_Abd' + s), cap)
    gate = '(%s %s 0.0 (%sNavMovementComponent.IsMovingOnGround%s %s))' % (K('SelectFloat'), tgt, BQ, BQ, CM)
    edits.append({'oldString': dec, 'newString': dec + NL + '  (set %sself.PS_XA%s%s (%s %s %s %s %s))' % (BQ, s, BQ, K('FInterpTo'), S('PS_XA' + s), gate, DT, S('PS_XS'))})
    sm = one(lambda x: x.strip().startswith('(set %sself.SM_Arm%s%s' % (BQ, s, BQ)), 'sm' + s)
    pa = 'PS_PAL' if s == 'L' else 'PS_PAR'; old = '(+ %s %s)' % (S(dl), S(pa)); assert old in sm
    edits.append({'oldString': sm, 'newString': sm.replace(old, '(+ (+ %s %s) %s)' % (S(dl), S('PS_XA' + s), S(pa)))})
# (B) MC tick constants -> variables
win = one(lambda x: x.strip().startswith('(if (and (> %s 0.34) (< %s 0.67))' % (S('MC_T'), S('MC_T'))), 'win')
edits.append({'oldString': win, 'newString': win.replace('(> %s 0.34)' % S('MC_T'), '(> %s %s)' % (S('MC_T'), S('MC_W0'))).replace('(< %s 0.67)' % S('MC_T'), '(< %s %s)' % (S('MC_T'), S('MC_W1')))})
off = one(lambda x: x.strip().startswith('(%sself.K2_AddActorWorldOffset%s self (* %s' % (BQ, BQ, S('MC_D'))), 'off')
assert off.count(' 0.33)) false true)') == 1
edits.append({'oldString': off, 'newString': off.replace(' 0.33)) false true)', ' (%s (- %s %s) 0.05))) false true)' % (K('FMax'), S('MC_W1'), S('MC_W0')))})
end = one(lambda x: x.strip() == '(if (> %s 2.2)' % S('MC_T'), 'end')
edits.append({'oldString': end, 'newString': end.replace('2.2)', S('MC_End') + ')')})
# MC start: also close-range Kind 2/3 above JU_HMax, any speed for a contact try; sets its window
mcs = one(lambda x: x.strip().startswith('(if (and (and (and (== %s 4.0) (> %s 0.5)) (< %s %s))' % (S('TR_Kind'), S('MC_On'), S('GT_Dist'), S('BR_DMax'))), 'mcs')
CLOSE = '(and (and (>= %s 2.0) (<= %s 3.0)) (< %s %s))' % (S('TR_Kind'), S('TR_Kind'), S('GT_Dist'), S('JU_DMax'))
mcs2 = mcs
mcs2 = mcs2.replace('(< %s %s))' % (SP, S('MC_MaxSp')), '(or (< %s %s) %s))' % (SP, S('MC_MaxSp'), S('CT_OverTry')), 1)
assert mcs2 != mcs and mcs2.count('CT_OverTry') == 1
ind = mcs[:len(mcs) - len(mcs.lstrip())]
edits.append({'oldString': mcs, 'newString': mcs2})
mct = one(lambda x: x.strip().startswith('(set %sself.MC_D%s' % (BQ, BQ)), 'mcd')
mcst = [i for i, x in enumerate(L) if x == mct][0]
seq = L[mcst:mcst + 9]; assert seq[-2].strip() == '(set %sself.MC_St%s 1.0)' % (BQ, BQ), seq[-2]
stl = seq[-2]
# MC start sets its own window (unique: the MC_St 1.0 line right after its MC_T 0.0)
blk_old = seq[-3] + NL + seq[-2]
assert d.count(blk_old) == 1
mi = stl[:len(stl) - len(stl.lstrip())]
edits.append({'oldString': blk_old, 'newString': blk_old + NL + mi + '(set %sself.MC_W0%s 0.34)' % (BQ, BQ) + NL + mi + '(set %sself.MC_W1%s 0.67)' % (BQ, BQ) + NL + mi + '(set %sself.MC_End%s 2.2)' % (BQ, BQ)})
# JU branch before the Kind 2 (GASP hurdle) branch
k2 = one(lambda x: x.strip() == '(if (== %s 2.0)' % S('TR_Kind'), 'k2')
k2i = k2[:len(k2) - len(k2.lstrip())]
jud = mct.strip().replace(S('MC_Face'), S('JU_Face')).replace(S('MC_Top'), S('JU_Top')).replace('self.MC_D' + BQ, 'self.MC_D' + BQ)
assert jud.count('JU_Face') == 1 and jud.count('JU_Top') == 1
cond = '(and (and (> %s 0.5) (and (%sself.GT_Ok%s) (%sself.GT_Room%s))) (and (and (>= %s %s) (<= %s %s)) (and %s (or (< %s %s) %s))))' % (
    S('JU_On'), BQ, BQ, BQ, BQ, S('GT_H'), S('JU_HMin'), S('GT_H'), S('JU_HMax'), CLOSE, SP, S('JU_MaxSp'), S('CT_OverTry'))
ROT = '(%sself.K2_SetActorRotation%s self (%s 0.0 0.0 (%s (* (.y %s) -1.0) (* (.x %s) -1.0))) false)' % (BQ, BQ, K('MakeRotator'), K('DegAtan2'), S('GT_N'), S('GT_N'))
b = k2i + '  '
ju = [k2i + '(if ' + cond, b + jud,
      b + '(%sCharacterMovementComponent.SetMovementMode%s %s "MOVE_Flying" 0)' % (BQ, BQ, CM),
      b + '(%sMovementComponent.StopMovementImmediately%s %s)' % (BQ, BQ, CM), b + ROT,
      b + '(%sPrimitiveComponent.SetCollisionResponseToChannel%s %s "ECC_WorldStatic" "ECR_Ignore")' % (BQ, BQ, S('CapsuleComponent')),
      b + '(%sAnimInstance.PlaySlotAnimationAsDynamicMontage%s (%sSkeletalMeshComponent.GetAnimInstance%s %s) "/Game/Sphirus/Player/Anim/Ledge/SphL_AS_Vault_MantleJumpUp_1m.SphL_AS_Vault_MantleJumpUp_1m" "DefaultSlot" 0.12 0.25 %s 1 -1.0 0.0)' % (BQ, BQ, BQ, BQ, S('Mesh'), S('MC_Rate')),
      b + '(set %sself.MC_T%s 0.0)' % (BQ, BQ), b + '(set %sself.MC_St%s 1.0)' % (BQ, BQ),
      b + '(set %sself.MC_W0%s %s)' % (BQ, BQ, S('JU_W0')), b + '(set %sself.MC_W1%s %s)' % (BQ, BQ, S('JU_W1')), b + '(set %sself.MC_End%s %s)' % (BQ, BQ, S('JU_End')),
      b + '(set %sself.TR_Fail%s false)' % (BQ, BQ), b + '(set %sself.TR_Kind%s 5.0))' % (BQ, BQ)]
# close range above JU_HMax (Kind 2/3) -> Kind 4 so the existing standing MantleClimb route takes it before the GASP run hurdle / mantle
tok = [k2i + '(if (and (and (> %s 0.5) (> %s %s)) (and %s (or (< %s %s) %s)))' % (S('JU_On'), S('GT_H'), S('JU_HMax'), CLOSE, SP, S('MC_MaxSp'), S('CT_OverTry')),
       k2i + '  (set %sself.TR_Kind%s 4.0))' % (BQ, BQ)]
edits.append({'oldString': k2, 'newString': NL.join(ju) + NL + NL.join(tok) + NL + k2})
# (C) wall run-up, before the ledge catch block of the tick
lg = one(lambda x: x.strip().startswith('(if (and (and (> %s 0.5) (< %s 0.5)) (and (and (%sNavMovementComponent.IsFalling%s %s) (<= %s 0.0))' % (S('LG_On'), S('LG_State'), BQ, BQ, CM, S('LG_Cool'))), 'lg')
li = lg[:len(lg) - len(lg.lstrip())]; c = li + '  '; c2 = c + '  '; c3 = c2 + '  '
Z50 = '(+ %s (%s 0.0 0.0 50.0))' % (LOC, K('MakeVector'))
HIT = '(%sGameplayStatics.BreakHitResult%s _outhit_wr1)' % (BQ, BQ)
IP = '(%s.ImpactPoint%s %s)' % (BQ, BQ, HIT); IN = '(%s.ImpactNormal%s %s)' % (BQ, BQ, HIT)
N2 = '(%s (.x %s) (.y %s) 0.0)' % (K('MakeVector'), IN, IN)
TOPS = '(+ (- %s (* %s 12.0)) (%s 0.0 0.0 %s))' % (IP, N2, K('MakeVector'), S('WR_HMax'))
TOPE = '(- %s (* %s 12.0))' % (IP, N2)
HIT2 = '(%sGameplayStatics.BreakHitResult%s _outhit_wr2)' % (BQ, BQ); TZ = '(.z (%s.ImpactPoint%s %s))' % (BQ, BQ, HIT2)
FEET = '(- (.z %s) 88.0)' % LOC
INTO = '(> (%s (%sself.GetLastMovementInputVector%s) (* %s -1.0)) 0.3)' % (K('Dot_VectorVector'), BQ, BQ, N2)
wr = [li + '(if (%sNavMovementComponent.IsMovingOnGround%s %s)' % (BQ, BQ, CM), c + '(set %sself.WR_Cnt%s 0.0))' % (BQ, BQ),
      li + '(set %sself.WR_T%s (- %s %s))' % (BQ, BQ, S('WR_T'), DT),
      li + '(if (and (and (and (> %s 0.5) (%sNavMovementComponent.IsFalling%s %s)) (and (< %s 0.5) (< %s 0.5))) (and (and (< %s %s) (<= %s 0.0)) (< (.z (%sself.GetVelocity%s)) %s)))' % (
          S('WR_On'), BQ, BQ, CM, S('LG_State'), S('FL_State'), S('WR_Cnt'), S('WR_N'), S('WR_T'), BQ, BQ, S('WR_VzMin')),
      c + '(bind (_outhit_wr1 _returnvalue_wr1) (%sKismetSystemLibrary.LineTraceSingle%s %s (+ %s (* %s %s))))' % (BQ, BQ, Z50, Z50, FWD, S('WR_DMax')),
      c + '(if (and (and _returnvalue_wr1 (< (%s (.z %s)) 0.3)) %s)' % (K('Abs'), IN, INTO),
      c2 + '(bind (_outhit_wr2 _returnvalue_wr2) (%sKismetSystemLibrary.LineTraceSingle%s %s %s))' % (BQ, BQ, TOPS, TOPE),
      c2 + '(if (and (and _returnvalue_wr2 (> (.z (%s.ImpactNormal%s %s)) 0.7)) (and (> (- %s (.z %s)) (+ %s %s)) (< (- %s %s) %s)))' % (
          BQ, BQ, HIT2, TZ, LOC, S('LG_HandUp'), S('LG_Snap'), TZ, FEET, S('WR_HMax')),
      c3 + '(set %sMovementComponent.Velocity%s (+ (* %s (* -1.0 %s)) (%s 0.0 0.0 %s)) %s)' % (BQ, BQ, N2, S('WR_Push'), K('MakeVector'), S('WR_Vz'), CM),
      c3 + '(set %sself.WR_Cnt%s (+ %s 1.0))' % (BQ, BQ, S('WR_Cnt')),
      c3 + '(set %sself.WR_T%s 0.3)' % (BQ, BQ),
      c3 + '(set %sself.TA_Assist%s 1.0)' % (BQ, BQ),
      c3 + '(%sAnimInstance.PlaySlotAnimationAsDynamicMontage%s (%sSkeletalMeshComponent.GetAnimInstance%s %s) "/Game/Sphirus/Player/Anim/Ledge/SphL_AS_Vault_MantleClimb.SphL_AS_Vault_MantleClimb" "DefaultSlot" 0.08 0.2 1.4 1 -1.0 0.3))))' % (BQ, BQ, BQ, BQ, S('Mesh'))]
# (E) SWIMMING: in a water physics volume the CMC swims (buoyancy SW_Buoy); the Unarmed swimming_loop / in_water_idle (retargeted
#     SphU_*) loop on the DefaultSlot (speed hysteresis SW_V0 / SW_V1) and the visible mesh is lowered by SW_Drop (eased, delta-applied
#     so the base offset is kept); leaving the water blends the slot out and the offset back to 0.
SWIM = '(%sNavMovementComponent.IsSwimming%s %s)' % (BQ, BQ, CM)
ANI = '(%sSkeletalMeshComponent.GetAnimInstance%s %s)' % (BQ, BQ, S('Mesh'))
WANT = '(%s 1.0 0.0 (> %s (%s %s %s (> %s 0.5))))' % (K('SelectFloat'), SP, K('SelectFloat'), S('SW_V0'), S('SW_V1'), S('SW_Clip'))
sw = [li + '(if (and (> %s 0.5) %s)' % (S('SW_On'), SWIM),
      c + '(set %sCharacterMovementComponent.Buoyancy%s %s %s)' % (BQ, BQ, S('SW_Buoy'), CM),
      c + '(if (or (< %s 0.5) (!= %s %s))' % (S('SW_Act'), WANT, S('SW_Clip')),
      c2 + '(set %sself.SW_Clip%s %s)' % (BQ, BQ, WANT), c2 + '(set %sself.SW_Act%s 1.0)' % (BQ, BQ),
      c2 + '(if (> %s 0.5)' % S('SW_Clip'),
      c3 + '(%sAnimInstance.PlaySlotAnimationAsDynamicMontage%s %s "/Game/Sphirus/Player/Anim/Unarmed/SphU_swimming_loop.SphU_swimming_loop" "DefaultSlot" 0.35 0.35 %s 1000 -1.0 0.0)' % (BQ, BQ, ANI, S('SW_Rate')),
      c3 + '(else (%sAnimInstance.PlaySlotAnimationAsDynamicMontage%s %s "/Game/Sphirus/Player/Anim/Unarmed/SphU_in_water_idle.SphU_in_water_idle" "DefaultSlot" 0.35 0.35 1.0 1000 -1.0 0.0))))' % (BQ, BQ, ANI),
      c + '(else (if (> %s 0.5)' % S('SW_Act'),
      c2 + '(set %sself.SW_Act%s 0.0)' % (BQ, BQ),
      c2 + '(%sAnimInstance.StopSlotAnimation%s %s 0.35 "DefaultSlot"))))' % (BQ, BQ, ANI),
      li + '(set %sself.SW_ZPrev%s %s)' % (BQ, BQ, S('SW_ZCur')),
      li + '(set %sself.SW_ZCur%s (%s %s (%s (%s %s %s (> %s 0.5)) 0.0 (and (> %s 0.5) %s)) %s %s))' % (BQ, BQ, K('FInterpTo'), S('SW_ZCur'), K('SelectFloat'), K('SelectFloat'), S('SW_Drop'), S('SW_DropI'), S('SW_Clip'), S('SW_On'), SWIM, DT, S('SW_ZK')),
      li + '(%sSceneComponent.K2_AddRelativeLocation%s %s (%s 0.0 0.0 (- %s %s)) false true)' % (BQ, BQ, S('Mesh'), K('MakeVector'), S('SW_ZPrev'), S('SW_ZCur'))]
edits.append({'oldString': lg, 'newString': NL.join(sw) + NL + NL.join(wr) + NL + lg})
# (D) contact over: try the traversal before the bump / stagger / retreat reaction of a torso contact
ck = one(lambda x: x == '    (set %sself.CT_Kind%s 1)' % (BQ, BQ), 'ck')
ci = '    '
over = [ck, ci + '(set %sself.CT_OverGo%s false)' % (BQ, BQ),
        ci + '(if (and (>= %s %s) (> %s 0.5))' % (S('CT_LastL'), S('CT_OverL'), S('CT_OverOn')),
        ci + '  (set %sself.CT_OverTry%s true)' % (BQ, BQ), ci + '  (set %sself.TR_Fail%s true)' % (BQ, BQ), ci + '  (set %sself.TR_Pend%s 0.0)' % (BQ, BQ),
        ci + '  (%sself.GR_TravTry%s)' % (BQ, BQ), ci + '  (set %sself.CT_OverTry%s false)' % (BQ, BQ),
        ci + '  (set %sself.CT_OverGo%s (not %s)))' % (BQ, BQ, S('TR_Fail'))]
edits.append({'oldString': ck, 'newString': NL.join(over)})
r64 = one(lambda x: x.strip() == '(if (>= _returnvalue_64 1)', 'r64')
edits.append({'oldString': r64, 'newString': r64.replace('(if (>= _returnvalue_64 1)', '(if (and (>= _returnvalue_64 1) (not %s))' % S('CT_OverGo'))})
for e in edits: assert d.count(e['oldString']) == 1, e['oldString'][:120]
if OFF:
    open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'm_r19_dry.txt'), 'w', encoding='utf8').write((NL + '=====' + NL).join(e['newString'] for e in edits)); print('DRY', len(edits)); sys.exit()
r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rv['revision'], 'scope': '', 'edits': edits})
print('EDIT', len(edits), 'ok' if not (isinstance(r2, dict) and r2.get('isError')) else str(r2)[:3000])
print('R19', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:600])

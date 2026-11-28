# m_dropstep13_mcp.py (MCP, in-memory): two more grounded moves (2026-11-28, user: "gerçekçilik katacak, ekstra hareketler ... hareket
# diline uyduğu şekilde ekle").
# (1) DROP INTO A HANG: Crouch pressed while standing (< 250 cm/s, on the ground, not hanging) with an edge DH_Fwd cm ahead (no floor within
#     150 cm below) and a vertical wall face under it -> she turns her back to the drop and lowers herself over the edge (SphL Braced
#     StandDropToIdle, root motion, world-static collision ignored meanwhile, end-pose error spread over clip 0.5-0.95 s) into the braced hang
#     (LG state machine: shimmy, leg-hook climb, back = let go). Otherwise Crouch toggles as before.
# (2) STEP-UP: a jump at a knee-high obstacle (30 < h < 80 cm, deep top, room on top, within 110 cm) plays SphL Vault_MantleStep (hand
#     support, one foot onto the top, step up) instead of a hop; clip face 55 cm / top 47 cm, offset over clip 0.45-0.8 s.
import json, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'ClaudeUnreal_20261105')); import umcp; umcp.init()
umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
NL = chr(10); BQ = chr(96); PA = '/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player'; BP = PA + '.BP_HybridA_Player'
have = json.dumps(T('BlueprintToolsets.BlueprintToolset.ListVariables', {'blueprint': {'refPath': BP}}))
for n, ty, ed in (('DH_On', 'float', 1), ('DH_Fwd', 'float', 1), ('DH_TurnT', 'float', 1), ('DH_St', 'float', 0), ('DH_T', 'float', 0), ('DH_D', 'Vector', 0), ('DH_Ok', 'bool', 0), ('DH_F', 'Vector', 0), ('DH_N', 'Vector', 0), ('DH_Top', 'float', 0),
                  ('MS_On', 'float', 1), ('MS_Face', 'float', 1), ('MS_Top', 'float', 1), ('MS_St', 'float', 0), ('MS_T', 'float', 0), ('MS_D', 'Vector', 0)):
    if '"%s"' % n not in have:
        T('BlueprintToolsets.BlueprintToolset.AddVariable', {'blueprint': {'refPath': BP}, 'name': n, 'typeName': ty})
        if ed: T('BlueprintToolsets.BlueprintToolset.SetVariableInstanceEditable', {'blueprint': {'refPath': BP}, 'variableName': n, 'bInstanceEditable': True})
T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False})
r = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': ''}); rv = r['content']['returnValue']; L = rv['dsl'].split(NL)
if any('DH_St' + BQ in x for x in L): print('DROPSTEP already'); sys.exit()
def K(f): return BQ + 'KismetMathLibrary.' + f + BQ
def S(v): return '(' + BQ + 'self.' + v + BQ + ')'
def SET(v, e): return '(set ' + BQ + 'self.' + v + BQ + ' ' + e + ')'
def V(x, y, z): return '(%s %s %s %s)' % (K('MakeVector'), x, y, z)
def HIT(h, f): return '(' + BQ + '.' + f + BQ + ' (' + BQ + 'GameplayStatics.BreakHitResult' + BQ + ' ' + h + '))'
def TRACE(a, b, h, ok): return '(bind (%s %s) (%sKismetSystemLibrary.LineTraceSingle%s %s %s))' % (h, ok, BQ, BQ, a, b)
AI = '(' + BQ + 'SkeletalMeshComponent.GetAnimInstance' + BQ + ' (' + BQ + 'self.Mesh' + BQ + '))'
def PLAY(n, rate): return '(%sAnimInstance.PlaySlotAnimationAsDynamicMontage%s %s "/Game/Sphirus/Player/Anim/Ledge/SphL_AS_%s.SphL_AS_%s" "DefaultSlot" 0.15 0.25 %s 1 -1.0 0.0)' % (BQ, BQ, AI, n, n, rate)
CMC = '(' + BQ + 'self.CharacterMovement' + BQ + ')'; CAP = '(' + BQ + 'self.CapsuleComponent' + BQ + ')'
ACT = '(' + BQ + 'self.K2_GetActorLocation' + BQ + ')'; FWD = '(' + BQ + 'self.GetActorForwardVector' + BQ + ' self)'
def MODE(m): return '(%sCharacterMovementComponent.SetMovementMode%s %s "MOVE_%s" 0)' % (BQ, BQ, CMC, m)
def COLL(r_): return '(%sPrimitiveComponent.SetCollisionResponseToChannel%s %s "ECC_WorldStatic" "ECR_%s")' % (BQ, BQ, CAP, r_)
def FACE(nv): return '(%sself.K2_SetActorRotation%s self (%s 0.0 0.0 (%s (* (.y %s) -1.0) (* (.x %s) -1.0))) false)' % (BQ, BQ, K('MakeRotator'), K('DegAtan2'), nv, nv)
edits = []
# ---------------- (1) crouch handler ----------------
a = [i for i, x in enumerate(L) if x.startswith('(event ' + BQ + 'EnhancedInput|/Game/Sphirus/Player/Input/IA_Sph_Crouch' + BQ)]; assert len(a) == 1
k0 = a[0]; k1 = k0
while not L[k1].strip().startswith('(:' + BQ + 'Started' + BQ): k1 += 1
old = NL.join(L[k1:k1 + 5]); assert old.strip().endswith('(' + BQ + 'self.Crouch' + BQ + ')))))'), old
FE = '(+ %s (* %s %s))' % (ACT, FWD, S('DH_Fwd'))                      # point ahead
ZF = '(- (.z %s) 88.0)' % ACT                                             # feet height
P1 = V('(.x %s)' % FE, '(.y %s)' % FE, '(.z %s)' % ACT); P2 = V('(.x %s)' % FE, '(.y %s)' % FE, '(- %s 150.0)' % ZF)
W1 = '(+ %s (%s (* (.x %s) (+ %s 30.0)) (* (.y %s) (+ %s 30.0)) (- %s 30.0)))' % (ACT, K('MakeVector'), FWD, S('DH_Fwd'), FWD, S('DH_Fwd'), '(- 0.0 118.0)')
W2 = '(+ %s (%s (* (.x %s) -20.0) (* (.y %s) -20.0) (- 0.0 118.0)))' % (ACT, K('MakeVector'), FWD, FWD)
N2 = V('(.x %s)' % S('DH_N'), '(.y %s)' % S('DH_N'), '0.0')
TP1 = '(+ (- %s (* %s 12.0)) %s)' % (HIT('_dhw', 'ImpactPoint'), N2, V('0.0', '0.0', '150.0'))
TP2 = '(- (- %s (* %s 12.0)) %s)' % (HIT('_dhw', 'ImpactPoint'), N2, V('0.0', '0.0', '30.0'))
ST = '(+ (- %s (* %s 25.0)) %s)' % (S('DH_F'), N2, V('0.0', '0.0', '88.0'))       # start capsule: 25 cm in from the face, standing on the top
HC = V('(+ (.x %s) (* (.x %s) %s))' % (S('DH_F'), S('DH_N'), S('LG_HandBack')), '(+ (.y %s) (* (.y %s) %s))' % (S('DH_F'), S('DH_N'), S('LG_HandBack')), '(- %s %s)' % (S('DH_Top'), S('LG_HandUp')))
PE = '(- (+ %s (* %s 57.0)) %s)' % (ST, N2, V('0.0', '0.0', '159.0'))        # predicted clip end (root moves 57 back / 159 down)
i1 = '    '; i2 = '      '; i3 = '        '; i4 = '          '
new = ['  (:' + BQ + 'Started' + BQ,
 i1 + SET('DH_Ok', 'false'),
 i1 + '(if (and (and (> %s 0.5) (%sNavMovementComponent.IsMovingOnGround%s %s)) (and (< %s 0.5) (< (%s (%sself.GetVelocity%s)) 250.0)))' % (S('DH_On'), BQ, BQ, CMC, S('LG_State'), K('VSizeXY'), BQ, BQ),
 i2 + TRACE(P1, P2, '_dhg', '_dhgok'),
 i2 + '(if (not _dhgok)',
 i3 + TRACE(W1, W2, '_dhw', '_dhwok'),
 i3 + '(if (and _dhwok (< (%s (.z %s)) 0.3))' % (K('Abs'), HIT('_dhw', 'ImpactNormal')),
 i4 + SET('DH_N', HIT('_dhw', 'ImpactNormal')),
 i4 + TRACE(TP1, TP2, '_dht', '_dhtok'),
 i4 + '(if (and _dhtok (> (.z %s) 0.7))' % HIT('_dht', 'ImpactNormal'),
 i4 + '  ' + SET('DH_F', HIT('_dhw', 'ImpactPoint')),
 i4 + '  ' + SET('DH_Top', '(.z %s)' % HIT('_dht', 'ImpactPoint')),
 i4 + '  ' + SET('DH_Ok', 'true') + '))))',
 i1 + '(if ' + S('DH_Ok'),
 i2 + SET('LG_N', N2),
 i2 + SET('LG_P', V('(- (.x %s) (* (.x %s) 12.0))' % (S('DH_F'), S('DH_N')), '(- (.y %s) (* (.y %s) 12.0))' % (S('DH_F'), S('DH_N')), S('DH_Top'))),
 i2 + SET('LG_C', HC),
 i2 + FACE(N2),
 i2 + SET('DH_T', '0.0'), i2 + SET('DH_St', '2.0'),
 i2 + '(else',
 i2 + '  (if (' + BQ + 'self.bIsCrouched' + BQ + ')',
 i2 + '    (' + BQ + 'self.UnCrouch' + BQ + ')',
 i2 + '    (else',
 i2 + '      (' + BQ + 'self.Crouch' + BQ + ')))))))']
edits.append({'oldString': old, 'newString': NL.join(new)})
# hold trace only after the clip start offset (LG_T > 0) - the drop starts on the top where the wall trace would miss
h = [i for i, x in enumerate(L) if x.strip() == '(if (and (< %s 2.5) (>= %s %s))' % (S('LG_State'), S('LG_PT'), S('LG_PullT'))]; assert len(h) == 1, h
edits.append({'oldString': L[h[0]], 'newString': L[h[0]].replace('(>= %s %s))' % (S('LG_PT'), S('LG_PullT')), '(and (>= %s %s) (> %s 0.0)))' % (S('LG_PT'), S('LG_PullT'), S('LG_T')))})
# ---------------- (2) step-up in the jump handler (before the leg-over block) ----------------
a = [i for i, x in enumerate(L) if x.strip().startswith('(if (and (and (== %s 4.0) (> %s 0.5))' % (S('TR_Kind'), S('MC_On')))]; assert len(a) == 1, a
x = L[a[0]]; ind = x[:len(x) - len(x.lstrip())]; j2 = ind + '  '
NG = V('(.x %s)' % S('GT_N'), '(.y %s)' % S('GT_N'), '0.0')
FD = '(%s (- %s %s) (* %s -1.0))' % (K('Dot_VectorVector'), V('(.x %s)' % S('GT_P'), '(.y %s)' % S('GT_P'), '0.0'), V('(.x %s)' % ACT, '(.y %s)' % ACT, '0.0'), NG)
ms = [ind + '(if (and (and (and (> %s 0.5) (%s)) (and %s (and (> %s 30.0) (< %s 80.0)))) (and (< %s 110.0) (or (not %s) (> %s 60.0))))' % (S('MS_On'), BQ + 'self.GT_Ok' + BQ, S('GT_Room'), S('GT_H'), S('GT_H'), S('GT_Dist'), S('GT_Done'), S('GT_D')),
 j2 + SET('MS_D', '(+ (* %s (* -1.0 (- %s %s))) %s)' % (NG, FD, S('MS_Face'), V('0.0', '0.0', '(- (- %s (- (.z %s) 88.0)) %s)' % (S('GT_Top'), ACT, S('MS_Top'))))),
 j2 + MODE('Flying'), j2 + '(%sMovementComponent.StopMovementImmediately%s %s)' % (BQ, BQ, CMC),
 j2 + FACE(NG), j2 + COLL('Ignore'), j2 + PLAY('Vault_MantleStep', '1.0'),
 j2 + SET('MS_T', '0.0'), j2 + SET('MS_St', '1.0'), j2 + SET('TR_Fail', 'false'), j2 + SET('TR_Kind', '6.0') + ')']
ms[0] = ms[0].replace('(%s)' % (BQ + 'self.GT_Ok' + BQ), S('GT_Ok'))
edits.append({'oldString': x, 'newString': NL.join(ms) + NL + x})
# ---------------- tick: drop / step offsets + ends ----------------
g = [i for i, x in enumerate(L) if x.strip() == '(' + BQ + 'self.GR_Foot' + BQ + ')']; assert len(g) == 1
x = L[g[0]]; ind = x[:len(x) - len(x.lstrip())]; t2 = ind + '  '; t3 = ind + '    '
# phase 2 (turn around in place - GASP plays its stand turn from the root offset), then phase 1 (lower over the edge)
PE2 = '(- (+ %s (* %s 57.0)) %s)' % (ACT, N2, V('0.0', '0.0', '159.0'))
t4 = ind + '      '
tk = [ind + '(if (> %s 1.5)' % S('DH_St'),
 t2 + SET('DH_T', '(+ %s %s)' % (S('DH_T'), S('GR_PDt'))),
 t2 + '(if (> (%s (%sself.GetVelocity%s)) 80.0)' % (K('VSizeXY'), BQ, BQ), t3 + SET('DH_St', '0.0') + ')',
 t2 + '(if (> %s %s)' % (S('DH_T'), S('DH_TurnT')),
 t3 + SET('DH_D', '(- %s %s)' % (S('LG_C'), PE2)),
 t3 + MODE('Flying'), t3 + '(%sMovementComponent.StopMovementImmediately%s %s)' % (BQ, BQ, CMC), t3 + COLL('Ignore'),
 t3 + PLAY('Ledge_Braced_StandDropToIdle', '1.0'),
 t3 + SET('DH_T', '0.0'), t3 + SET('DH_St', '1.0'),
 t3 + SET('LG_Room', '1.0'), t3 + SET('LG_Jump', '0.0'), t3 + SET('BR_Gate', '0.0'), t3 + SET('LG_ShT', '-1.0'),
 t3 + SET('LG_PullT', '0.0'), t3 + SET('LG_PT', '1.0'), t3 + SET('LG_T', '-0.75'), t3 + SET('LG_State', '1.0') + '))',
 ind + '(if (and (> %s 0.5) (< %s 1.5))' % (S('DH_St'), S('DH_St')),
 t2 + SET('DH_T', '(+ %s %s)' % (S('DH_T'), S('GR_PDt'))),
 t2 + '(if (and (> %s 0.5) (< %s 0.95))' % (S('DH_T'), S('DH_T')),
 t3 + '(%sself.K2_AddActorWorldOffset%s self (* %s (/ %s 0.45)) false true))' % (BQ, BQ, S('DH_D'), S('GR_PDt')),
 t2 + '(if (> %s 1.8)' % S('DH_T'), t3 + COLL('Block'), t3 + SET('DH_St', '0.0') + '))',
 ind + '(if (> %s 0.5)' % S('MS_St'),
 t2 + SET('MS_T', '(+ %s %s)' % (S('MS_T'), S('GR_PDt'))),
 t2 + '(if (and (> %s 0.45) (< %s 0.8))' % (S('MS_T'), S('MS_T')),
 t3 + '(%sself.K2_AddActorWorldOffset%s self (* %s (/ %s 0.35)) false true))' % (BQ, BQ, S('MS_D'), S('GR_PDt')),
 t2 + '(if (not (%sNavMovementComponent.IsFlying%s %s))' % (BQ, BQ, CMC), t3 + MODE('Flying') + ')',
 t2 + '(if (> %s 1.72)' % S('MS_T'), t3 + COLL('Block'), t3 + MODE('Walking'), t3 + SET('MS_St', '0.0') + '))',
 # safety: never stay world-static-ignoring outside the ledge / climb states (a let-go with collision off fell through the floor)
 ind + '(if (and (and (not (%sNavMovementComponent.IsFlying%s %s)) (< %s 0.5)) (and (and (< %s 0.5) (< %s 0.5)) (< %s 0.5)))' % (BQ, BQ, CMC, S('LG_State'), S('MC_St'), S('MS_St'), S('DH_St')),
 t2 + COLL('Block') + ')']
edits.append({'oldString': x, 'newString': NL.join(tk) + NL + x})
r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rv['revision'], 'scope': '', 'edits': edits})
print('DROPSTEP', 'ok' if not (isinstance(r2, dict) and r2.get('isError')) else str(r2)[:3000], str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:300])

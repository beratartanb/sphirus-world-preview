# m_mclimb13_mcp.py (MCP, in-memory): leg-over climb (2026-11-28, user: "iki kolu ile böyle kendini kaldıramaz, tutunup bir bacağını üst
# yüzeye yatırıp ayak ucuyla tutmaya çalışıp kendini çapraz olarak yukarı çıkarmaya çalışacak"). A jump that would start the GASP Climb
# (TR_Kind 4) within BR_DMax cm of the wall plays SphL_AS_Vault_MantleClimb (crouch, jump, grab, right foot onto the top, diagonal pull-up,
# stand) with root motion, flying, world-static collision ignored. Clip ledge (driver skeleton): wall face 78 cm ahead of the start root,
# top 196 cm above it -> the difference to the traced wall (GT_P / GT_N / GT_Top) is added as a world offset spread over the jump window
# (clip 0.34..0.67 s). Ends after the clip (rate MC_Rate). Takes precedence over the braced route (MC_On).
import json, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'ClaudeUnreal_20261105')); import umcp; umcp.init()
umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
NL = chr(10); PA = '/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player'; BP = PA + '.BP_HybridA_Player'
have = json.dumps(T('BlueprintToolsets.BlueprintToolset.ListVariables', {'blueprint': {'refPath': BP}}))
for n, ty, ed in (('MC_On', 'float', 1), ('MC_Rate', 'float', 1), ('MC_Face', 'float', 1), ('MC_Top', 'float', 1), ('MC_T', 'float', 0), ('MC_St', 'float', 0), ('MC_D', 'Vector', 0)):
    if '"%s"' % n not in have:
        T('BlueprintToolsets.BlueprintToolset.AddVariable', {'blueprint': {'refPath': BP}, 'name': n, 'typeName': ty})
        if ed: T('BlueprintToolsets.BlueprintToolset.SetVariableInstanceEditable', {'blueprint': {'refPath': BP}, 'variableName': n, 'bInstanceEditable': True})
T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False})
r = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': ''}); rv = r['content']['returnValue']; L = rv['dsl'].split(NL)
if any('MC_St`' in x for x in L): print('MCLIMB already'); sys.exit()
K = lambda f: '`KismetMathLibrary.%s`' % f; AI = '(`SkeletalMeshComponent.GetAnimInstance` (`self.Mesh`))'
CLIP = '"/Game/Sphirus/Player/Anim/Ledge/SphL_AS_Vault_MantleClimb.SphL_AS_Vault_MantleClimb"'
N2 = '(%s (.x (`self.GT_N`)) (.y (`self.GT_N`)) 0.0)' % K('MakeVector'); A_ = '(`self.K2_GetActorLocation`)'
edits = []
a = [i for i, x in enumerate(L) if x.strip().startswith('(if (and (and (== (`self.TR_Kind`) 4.0) (> (`self.BR_On`) 0.5))')]; assert len(a) == 1, a
x = L[a[0]]; ind = x[:len(x) - len(x.lstrip())]; i2 = ind + '  '
# face distance from the capsule centre (horizontal, along -N) and the needed forward / vertical offsets
FD = '(%s (- (%s (.x (`self.GT_P`)) (.y (`self.GT_P`)) 0.0) (%s (.x %s) (.y %s) 0.0)) (* %s -1.0))' % (K('Dot_VectorVector'), K('MakeVector'), K('MakeVector'), A_, A_, N2)
blk = [ind + '(if (and (and (== (`self.TR_Kind`) 4.0) (> (`self.MC_On`) 0.5)) (< (`self.GT_Dist`) (`self.BR_DMax`)))',
 i2 + '(set `self.MC_D` (+ (* %s (* -1.0 (- %s (`self.MC_Face`)))) (%s 0.0 0.0 (- (- (`self.GT_Top`) (- (.z %s) 88.0)) (`self.MC_Top`)))))' % (N2, FD, K('MakeVector'), A_),
 i2 + '(`CharacterMovementComponent.SetMovementMode` (`self.CharacterMovement`) "MOVE_Flying" 0)',
 i2 + '(`MovementComponent.StopMovementImmediately` (`self.CharacterMovement`))',
 i2 + '(`self.K2_SetActorRotation` self (%s 0.0 0.0 (%s (* (.y (`self.GT_N`)) -1.0) (* (.x (`self.GT_N`)) -1.0))) false)' % (K('MakeRotator'), K('DegAtan2')),
 i2 + '(`PrimitiveComponent.SetCollisionResponseToChannel` (`self.CapsuleComponent`) "ECC_WorldStatic" "ECR_Ignore")',
 i2 + '(`AnimInstance.PlaySlotAnimationAsDynamicMontage` %s %s "DefaultSlot" 0.15 0.25 (`self.MC_Rate`) 1 -1.0 0.0)' % (AI, CLIP),
 i2 + '(set `self.MC_T` 0.0)',
 i2 + '(set `self.MC_St` 1.0)',
 i2 + '(set `self.TR_Fail` false)',
 i2 + '(set `self.TR_Kind` 5.0))']
edits.append({'oldString': x, 'newString': NL.join(blk) + NL + x})
# tick: offset during the jump window, flying guard, end
g = [i for i, x in enumerate(L) if x.strip() == '(`self.GR_Foot`)']; assert len(g) == 1
x = L[g[0]]; ind = x[:len(x) - len(x.lstrip())]; i2 = ind + '  '; i3 = ind + '    '
R_ = '(%s (`self.MC_Rate`) 0.1)' % K('FMax')
tk = [ind + '(if (> (`self.MC_St`) 0.5)',
 i2 + '(set `self.MC_T` (+ (`self.MC_T`) (* (`self.GR_PDt`) %s)))' % R_,
 i2 + '(if (and (> (`self.MC_T`) 0.34) (< (`self.MC_T`) 0.67))',
 i3 + '(`self.K2_AddActorWorldOffset` self (* (`self.MC_D`) (/ (* (`self.GR_PDt`) %s) 0.33)) false true))' % R_,
 i2 + '(if (not (`NavMovementComponent.IsFlying` (`self.CharacterMovement`)))',
 i3 + '(`CharacterMovementComponent.SetMovementMode` (`self.CharacterMovement`) "MOVE_Flying" 0))',
 i2 + '(if (> (`self.MC_T`) 2.2)',
 i3 + '(`PrimitiveComponent.SetCollisionResponseToChannel` (`self.CapsuleComponent`) "ECC_WorldStatic" "ECR_Block")',
 i3 + '(`CharacterMovementComponent.SetMovementMode` (`self.CharacterMovement`) "MOVE_Walking" 0)',
 i3 + '(set `self.MC_St` 0.0)))']
edits.append({'oldString': x, 'newString': NL.join(tk) + NL + x})
r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rv['revision'], 'scope': '', 'edits': edits})
print('MCLIMB', 'ok' if not (isinstance(r2, dict) and r2.get('isError')) else str(r2)[:3000], str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:300])

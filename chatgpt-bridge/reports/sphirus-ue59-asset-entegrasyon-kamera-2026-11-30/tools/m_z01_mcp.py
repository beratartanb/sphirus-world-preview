# m_z01_mcp.py (MCP, in-memory + compile): BP_Sph_TravZone = the single owner of traversal-lab zone actions (pack demo features that are
# not locomotion states). Instance data: Steps (montage chain), Radius, ZoneName. IA_Sph_Use (not consumed) near the zone: player snapped to the
# zone transform (feet on the actor, facing +X), collision off + MOVE_Flying, Steps played back to back with root motion, then collision on +
# MOVE_Falling (CMC lands it). No pawn edit.
import sys
sys.path.insert(0, r'C:\Users\berat\Documents\Unreal Projects\sphirus_UE59\Tools\ClaudeUnreal_20261105'); import umcp; umcp.init(); umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
D = '/Game/Sphirus/Player/Traversal/Zones'; N = 'BP_Sph_TravZone'; PA = D + '/' + N; BP = PA + '.' + N
if '--write' not in sys.argv:
    r = T('BlueprintToolsets.BlueprintToolset.Create', {'folderPath': D, 'assetName': N, 'assetType': {'refPath': '/Script/Engine.Actor'}}); print('CREATE', str(r)[:200])
    B = {'blueprint': {'refPath': BP}}
    print('V', str(T('BlueprintToolsets.BlueprintToolset.AddObjectVariable', dict(B, name='Steps', objectClass={'refPath': '/Script/Engine.AnimMontage'}, options={'containerType': 'Array', 'category': 'Zone'})))[:160])
    print('V', str(T('BlueprintToolsets.BlueprintToolset.AddVariable', dict(B, name='Radius', typeName='float', options={'category': 'Zone'})))[:160])
    print('V', str(T('BlueprintToolsets.BlueprintToolset.AddVariable', dict(B, name='ZoneName', typeName='string', options={'category': 'Zone'})))[:160])
    print('V', str(T('BlueprintToolsets.BlueprintToolset.AddVariable', dict(B, name='Idx', typeName='int')))[:160])
    print('V', str(T('BlueprintToolsets.BlueprintToolset.AddVariable', dict(B, name='Busy', typeName='bool')))[:160])
    print('V', str(T('BlueprintToolsets.BlueprintToolset.AddObjectVariable', dict(B, name='Who', objectClass={'refPath': '/Script/Engine.Character'})))[:160])
    for v in ('Steps', 'Radius', 'ZoneName'):
        print('IE', str(T('BlueprintToolsets.BlueprintToolset.SetVariableInstanceEditable', dict(B, variableName=v, bInstanceEditable=True)))[:120])
DSL = r'''
(event `self.ReceiveBeginPlay`
  (`Actor.EnableInput` self (`GameplayStatics.GetPlayerController` 0)))

(event `EnhancedInput|/Game/Sphirus/Player/Input/IA_Sph_Use`
  (:`Started`
    (bind _pc (`GameplayStatics.GetPlayerCharacter` 0))
    (if (and (not (`self.Busy`)) (< (`KismetMathLibrary.VSize` (- (`Actor.K2_GetActorLocation` _pc) (`Actor.K2_GetActorLocation` self))) (`self.Radius`)) (> (`Array.Length` (`self.Steps`)) 0))
      (set `self.Busy` true)
      (set `self.Who` _pc)
      (set `self.Idx` 0)
      (`Actor.K2_SetActorLocationAndRotation` _pc (+ (`Actor.K2_GetActorLocation` self) (`KismetMathLibrary.MakeVector` 0.0 0.0 (`CapsuleComponent.GetScaledCapsuleHalfHeight` (`Character.CapsuleComponent` _pc)))) (`Actor.K2_GetActorRotation` self) false true)
      (`Actor.SetActorEnableCollision` _pc false)
      (`CharacterMovementComponent.SetMovementMode` (`Character.CharacterMovement` _pc) "MOVE_Flying" 0)
      (`self.ZNext`))))

(event `ZNext`
  (if (< (`self.Idx`) (`Array.Length` (`self.Steps`)))
    (bind _d (`Character.PlayAnimMontage` (`self.Who`) (`Array.Get` (`self.Steps`) (`self.Idx`)) 1.0 "None"))
    (set `self.Idx` (+ (`self.Idx`) 1))
    (`KismetSystemLibrary.Delay` (`KismetMathLibrary.FMax` 0.05 (- _d 0.12)))
    (`self.ZNext`)
    (else
      (`Actor.SetActorEnableCollision` (`self.Who`) true)
      (`CharacterMovementComponent.SetMovementMode` (`Character.CharacterMovement` (`self.Who`)) "MOVE_Falling" 0)
      (set `self.Busy` false))))
'''
if '--create' in sys.argv: sys.exit()
r = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': ''}); rv = r['content']['returnValue'] if isinstance(r.get('content'), dict) else None
print('READ', str(r)[:200] if rv is None else rv['revision'])
w = T('BlueprintToolsets.BlueprintDslToolset.Write', {'assetPath': PA, 'scope': '', 'dsl': DSL})
print('WRITE', str(w)[:1500])
print('COMPILE', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:600])

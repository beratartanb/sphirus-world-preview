# m_z02_mcp.py <part>: write BP_Sph_TravZone graph in parts (part 1 = ZNext step chain, part 2 = Tick trigger). Use = IA_Sph_Use's key
# (LeftMouseButton in IMC_GR_SFGameplay) or gamepad face-left, polled with WasInputKeyJustPressed (plain actors get no Enhanced action events).
import sys
sys.path.insert(0, r'C:\Users\berat\Documents\Unreal Projects\sphirus_UE59\Tools\ClaudeUnreal_20261105'); import umcp; umcp.init(); umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
PA = '/Game/Sphirus/Player/Traversal/Zones/BP_Sph_TravZone'; BP = PA + '.BP_Sph_TravZone'
P1 = r'''
(event `ZNext`
  (if (< (`self.Idx`) (`KismetArrayLibrary.Array_Length` (`self.Steps`)))
    (bind _d (`Character.PlayAnimMontage` (`self.Who`) (`|GetArrayItem` (`self.Steps`) (`self.Idx`)) 1.0 "None"))
    (set `self.Idx` (+ (`self.Idx`) 1))
    (`KismetSystemLibrary.Delay` (`KismetMathLibrary.FMax` 0.05 (- _d 0.12)))
    (`self.ZNext`)
    (else
      (`Actor.SetActorEnableCollision` (`self.Who`) true)
      (`CharacterMovementComponent.SetMovementMode` (`Character.CharacterMovement` (`self.Who`)) "MOVE_Falling" 0)
      (set `self.Busy` false))))
'''
P2 = r'''
(event `self.ReceiveTick`
  (params (DeltaSeconds))
  (bind _pcon (`GameplayStatics.GetPlayerController` 0))
  (bind _pc (`GameplayStatics.GetPlayerCharacter` 0))
  (if (and (not (`self.Busy`)) (or (`PlayerController.WasInputKeyJustPressed` _pcon (struct :`KeyName` "LeftMouseButton")) (`PlayerController.WasInputKeyJustPressed` _pcon (struct :`KeyName` "Gamepad_FaceButton_Left"))) (< (`KismetMathLibrary.VSize` (- (`Actor.K2_GetActorLocation` _pc) (`Actor.K2_GetActorLocation` self))) (`self.Radius`)))
    (set `self.Busy` true)
    (set `self.Who` _pc)
    (set `self.Idx` 0)
    (`Actor.K2_SetActorLocationAndRotation` _pc (+ (`Actor.K2_GetActorLocation` self) (`KismetMathLibrary.MakeVector` 0.0 0.0 (`CapsuleComponent.GetScaledCapsuleHalfHeight` (`Character.CapsuleComponent` _pc)))) (`Actor.K2_GetActorRotation` self) false true)
    (`Actor.SetActorEnableCollision` _pc false)
    (`CharacterMovementComponent.SetMovementMode` (`Character.CharacterMovement` _pc) "MOVE_Flying" 0)
    (`self.ZNext`)))
'''
part = sys.argv[1]
w = T('BlueprintToolsets.BlueprintDslToolset.Write', {'assetPath': PA, 'scope': '', 'dsl': P1 if part == '1' else P2})
print('WRITE', part, str(w)[:1800])
print('COMPILE', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:600])

# m_z03_mcp.py: BP_Sph_TravZone grid mode (input-driven hang / climb) - same owner, no new system.
# Mode 0 = chain (entry Steps then end). Mode 1 = grid: after the entry Steps the player holds MIdle; W/A/S/D or left stick move one cell
# (MUp/MDown/MLeft/MRight, cycled for alternating hands), limited by XMin..XMax and 0..YMax; Up at YMax plays MTop (exit, e.g. climb onto the
# top), Down at 0 plays MBottom (exit) or drops when MBottom is empty; Q / gamepad Y drops (C = crouch, B = interact). Move input is ignored by the controller while a
# zone runs (no drift/turn in Flying), raw keys are polled. --vars adds variables, --write writes the graph; save in between.
import sys
sys.path.insert(0, r'C:\Users\berat\Documents\Unreal Projects\sphirus_UE59\Tools\ClaudeUnreal_20261105'); import umcp; umcp.init(); umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
PA = '/Game/Sphirus/Player/Traversal/Zones/BP_Sph_TravZone'; BP = PA + '.BP_Sph_TravZone'; B = {'blueprint': {'refPath': BP}}
if '--vars' in sys.argv:
    M = {'refPath': '/Script/Engine.AnimMontage'}
    for n in ('MUp', 'MDown', 'MLeft', 'MRight', 'MTop', 'MBottom'):
        print(n, str(T('BlueprintToolsets.BlueprintToolset.AddObjectVariable', dict(B, name=n, objectClass=M, options={'containerType': 'Array', 'category': 'Zone'})))[:90])
    print('Chain', str(T('BlueprintToolsets.BlueprintToolset.AddObjectVariable', dict(B, name='Chain', objectClass=M, options={'containerType': 'Array'})))[:90])
    print('MIdle', str(T('BlueprintToolsets.BlueprintToolset.AddObjectVariable', dict(B, name='MIdle', objectClass=M, options={'category': 'Zone'})))[:90])
    for n in ('Mode', 'XMin', 'XMax', 'YMax'):
        print(n, str(T('BlueprintToolsets.BlueprintToolset.AddVariable', dict(B, name=n, typeName='int', options={'category': 'Zone'})))[:90])
    for n in ('PX', 'PY', 'Cyc'):
        print(n, str(T('BlueprintToolsets.BlueprintToolset.AddVariable', dict(B, name=n, typeName='int')))[:90])
    for n in ('Grid', 'Exiting'):
        print(n, str(T('BlueprintToolsets.BlueprintToolset.AddVariable', dict(B, name=n, typeName='bool')))[:90])
    for v in ('MUp', 'MDown', 'MLeft', 'MRight', 'MTop', 'MBottom', 'MIdle', 'Mode', 'XMin', 'XMax', 'YMax'):
        T('BlueprintToolsets.BlueprintToolset.SetVariableInstanceEditable', dict(B, variableName=v, bInstanceEditable=True))
    print('COMPILE', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:200])
def K(name): return '(struct :`KeyName` "%s")' % name
def down(*keys): return '(or ' + ' '.join('(`PlayerController.IsInputKeyDown` _pcon %s)' % K(k) for k in keys) + ' false)'
def play(arr): return '(`Character.PlayAnimMontage` (`self.Who`) (`|GetArrayItem` (`self.%s`) (mod (`self.Cyc`) (`KismetArrayLibrary.Array_Length` (`self.%s`)))) 1.0 "None")' % (arr, arr)
def has(arr): return '(> (`KismetArrayLibrary.Array_Length` (`self.%s`)) 0)' % arr
def exit_with(arr): return '(set `self.Exiting` true) (set `self.Grid` false) (set `self.Chain` (`self.%s`)) (set `self.Idx` 0) (`self.ZNext`)' % arr
DSL = r'''
(event `self.ReceiveTick`
  (params (DeltaSeconds))
  (bind _pcon (`GameplayStatics.GetPlayerController` 0))
  (bind _pc (`GameplayStatics.GetPlayerCharacter` 0))
  (if (`self.Grid`)
    (`self.ZGrid`)
    (else
      (if (and (not (`self.Busy`)) (or (`PlayerController.WasInputKeyJustPressed` _pcon (struct :`KeyName` "LeftMouseButton")) (`PlayerController.WasInputKeyJustPressed` _pcon (struct :`KeyName` "Gamepad_FaceButton_Left"))) (< (`KismetMathLibrary.VSize` (- (`Actor.K2_GetActorLocation` _pc) (`Actor.K2_GetActorLocation` self))) (`self.Radius`)))
        (set `self.Busy` true)
        (set `self.Who` _pc)
        (set `self.Idx` 0)
        (set `self.Exiting` false)
        (set `self.Chain` (`self.Steps`))
        (`Controller.SetIgnoreMoveInput` _pcon true)
        (`Actor.K2_SetActorLocationAndRotation` _pc (+ (`Actor.K2_GetActorLocation` self) (`KismetMathLibrary.MakeVector` 0.0 0.0 (`CapsuleComponent.GetScaledCapsuleHalfHeight` (`Character.CapsuleComponent` _pc)))) (`Actor.K2_GetActorRotation` self) false true)
        (`Actor.SetActorEnableCollision` _pc false)
        (`CharacterMovementComponent.SetMovementMode` (`Character.CharacterMovement` _pc) "MOVE_Flying" 0)
        (`self.ZNext`)))))

(event `ZNext`
  (if (< (`self.Idx`) (`KismetArrayLibrary.Array_Length` (`self.Chain`)))
    (bind _d (`Character.PlayAnimMontage` (`self.Who`) (`|GetArrayItem` (`self.Chain`) (`self.Idx`)) 1.0 "None"))
    (set `self.Idx` (+ (`self.Idx`) 1))
    (`KismetSystemLibrary.Delay` (`KismetMathLibrary.FMax` 0.05 (- _d 0.04)))
    (`self.ZNext`)
    (else
      (if (and (== (`self.Mode`) 1) (not (`self.Exiting`)))
        (set `self.PX` 0)
        (set `self.PY` 0)
        (set `self.Cyc` 0)
        (set `self.Grid` true)
        (else
          (`self.ZEnd`))))))

(event `ZEnd`
  (`Character.StopAnimMontage` (`self.Who`) null)
  (`Actor.K2_SetActorLocation` (`self.Who`) (+ (`Actor.K2_GetActorLocation` (`self.Who`)) (`KismetMathLibrary.MakeVector` 0.0 0.0 12.0)) false true)
  (set `self.Grid` false)
  (set `self.Exiting` false)
  (`Actor.SetActorEnableCollision` (`self.Who`) true)
  (`CharacterMovementComponent.SetMovementMode` (`Character.CharacterMovement` (`self.Who`)) "MOVE_Falling" 0)
  (`Controller.ResetIgnoreMoveInput` (`GameplayStatics.GetPlayerController` 0))
  (set `self.Busy` false))

(event `ZGrid`
  (bind _pcon (`GameplayStatics.GetPlayerController` 0))
  (bind _m (`Character.GetCurrentMontage` (`self.Who`)))
  (if DROP
    (`self.ZEnd`)
    (elif (or (== _m null) (== _m (`self.MIdle`)))
    (bind _lx (`PlayerController.GetInputAnalogKeyState` _pcon (struct :`KeyName` "Gamepad_LeftX")))
    (bind _ly (`PlayerController.GetInputAnalogKeyState` _pcon (struct :`KeyName` "Gamepad_LeftY")))
    (if (and (or RIGHT (> _lx 0.5)) (< (`self.PX`) (`self.XMax`)) HAS_R)
        PLAY_R
        (set `self.PX` (+ (`self.PX`) 1))
        (set `self.Cyc` (+ (`self.Cyc`) 1))
        (elif (and (or LEFT (< _lx -0.5)) (> (`self.PX`) (`self.XMin`)) HAS_L)
          PLAY_L
          (set `self.PX` (- (`self.PX`) 1))
          (set `self.Cyc` (+ (`self.Cyc`) 1))
          (elif (or UP (> _ly 0.5))
            (if (and (< (`self.PY`) (`self.YMax`)) HAS_U)
              PLAY_U
              (set `self.PY` (+ (`self.PY`) 1))
              (set `self.Cyc` (+ (`self.Cyc`) 1))
              (elif HAS_T
                EXIT_T))
            (elif (or DOWN (< _ly -0.5))
              (if (and (> (`self.PY`) 0) HAS_D)
                PLAY_D
                (set `self.PY` (- (`self.PY`) 1))
                (set `self.Cyc` (+ (`self.Cyc`) 1))
                (elif HAS_B
                  EXIT_B
                  (else
                    (`self.ZEnd`))))
              (elif (== _m null)
                (`Character.PlayAnimMontage` (`self.Who`) (`self.MIdle`) 1.0 "None")))))))))
'''
for k, v in {'DROP': down('Q', 'Gamepad_FaceButton_Top'), 'RIGHT': down('D'), 'LEFT': down('A'), 'UP': down('W'), 'DOWN': down('S'),
             'HAS_R': has('MRight'), 'HAS_L': has('MLeft'), 'HAS_U': has('MUp'), 'HAS_D': has('MDown'), 'HAS_T': has('MTop'), 'HAS_B': has('MBottom'),
             'PLAY_R': play('MRight'), 'PLAY_L': play('MLeft'), 'PLAY_U': play('MUp'), 'PLAY_D': play('MDown'), 'EXIT_T': exit_with('MTop'), 'EXIT_B': exit_with('MBottom')}.items():
    DSL = DSL.replace(k, v)
if '--write' in sys.argv:
    w = T('BlueprintToolsets.BlueprintDslToolset.Write', {'assetPath': PA, 'scope': '', 'dsl': DSL})
    print('WRITE', ('ok ' + str(w.get('content', {}).get('returnValue', {}).get('warnings', ''))[:300]) if not w.get('isError') else str(w)[:2500])
    print('COMPILE', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:300])
if '--print' in sys.argv: print(DSL)

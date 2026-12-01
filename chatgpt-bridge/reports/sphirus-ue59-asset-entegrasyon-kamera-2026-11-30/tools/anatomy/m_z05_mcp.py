# (v10 2026-12-01: the zone ticks AFTER the pawn and BEFORE its mesh, so the pawn samples the driver hands before the join shift moves the capsule)
# m_z05_mcp.py: BP_Sph_TravZone v5 (2026-12-01, anatomy pass). Same single owner; fixes measured root causes of the lab traversal defects:
#  1. gaps: the next montage was started after the previous one had ended (>= 1 frame of the locomotion pose every step) -> montages hold their
#     last frame (auto blend-out off) and the zone polls position >= length, then plays the next with a linear blend BT.
#  2. root conventions: chained clips have different root bases (ladder idle root on the ground, loops 38-41 cm up; ledge clips 126-170 cm off)
#     -> FixK/FixV ("A>B" -> actor-local capsule shift, zone_data.py) applied linearly over the same blend (zero pose pop).
#  3. root motion lost in blends / frame steps -> closed loop: expected capsule = P0 + R0 * TravV[clip]; the error joins the same shift.
#  4. exit: Walking (floor snap) instead of Falling + landing clip after climbing onto a platform; falls only when there is no floor.
# --vars adds variables; --write writes the graph (replaces Tick/ZNext/ZEnd/ZGrid, adds ZChain/ZPlay); --data sets FixK/FixV/TravK/TravV defaults.
import sys, json
sys.path.insert(0, r'C:\Users\berat\Documents\Unreal Projects\sphirus_UE59\Tools\ClaudeUnreal_20261105'); import umcp; umcp.init(); umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
PA = '/Game/Sphirus/Player/Traversal/Zones/BP_Sph_TravZone'; BP = PA + '.BP_Sph_TravZone'; B = {'blueprint': {'refPath': BP}}
if '--vars' in sys.argv:
    M = {'refPath': '/Script/Engine.AnimMontage'}
    for n in ('Nxt', 'Prev'): print(n, str(T('BlueprintToolsets.BlueprintToolset.AddObjectVariable', dict(B, name=n, objectClass=M)))[:80])
    for n, t in (('Sh', 'Vector'), ('P0', 'Vector'), ('R0', 'Rotator'), ('ShT', 'float'), ('BT', 'float'), ('Skip', 'bool'), ('Ending', 'bool')):
        print(n, str(T('BlueprintToolsets.BlueprintToolset.AddVariable', dict(B, name=n, typeName=t)))[:80])
    for n, t in (('FixK', 'String'), ('TravK', 'String'), ('FixV', 'Vector'), ('TravV', 'Vector')):
        print(n, str(T('BlueprintToolsets.BlueprintToolset.AddVariable', dict(B, name=n, typeName=t, options={'containerType': 'Array'})))[:80])
    print('CamKind', str(T('BlueprintToolsets.BlueprintToolset.AddVariable', dict(B, name='CamKind', typeName='int', options={'category': 'Zone'})))[:80]); T('BlueprintToolsets.BlueprintToolset.SetVariableInstanceEditable', dict(B, variableName='CamKind', bInstanceEditable=True))
    for n, t in (('FixT', 'float'), ('FixS', 'Vector')): print(n, str(T('BlueprintToolsets.BlueprintToolset.AddVariable', dict(B, name=n, typeName=t, options={'containerType': 'Array'})))[:80])
    for n, t in (('Trig', 'int'), ('NatR', 'float'), ('Hold', 'float'), ('Pre', 'Vector')):
        print(n, str(T('BlueprintToolsets.BlueprintToolset.AddVariable', dict(B, name=n, typeName=t, options={'category': 'Zone'} if n in ('Trig', 'NatR') else {})))[:80])
    for v in ('Trig', 'NatR'): T('BlueprintToolsets.BlueprintToolset.SetVariableInstanceEditable', dict(B, variableName=v, bInstanceEditable=True))
    print('Grip', str(T('BlueprintToolsets.BlueprintToolset.AddVariable', dict(B, name='Grip', typeName='float', options={'category': 'Zone'})))[:80]); T('BlueprintToolsets.BlueprintToolset.SetVariableInstanceEditable', dict(B, variableName='Grip', bInstanceEditable=True))
    for n in ('FootWall', 'SnapZ', 'SnapP'): print(n, str(T('BlueprintToolsets.BlueprintToolset.AddVariable', dict(B, name=n, typeName='float', options={'category': 'Zone'})))[:80]); T('BlueprintToolsets.BlueprintToolset.SetVariableInstanceEditable', dict(B, variableName=n, bInstanceEditable=True))
    print('COMPILE', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:200])
def K(name): return '(struct :`KeyName` "%s")' % name
def down(*keys): return '(or ' + ' '.join('(`PlayerController.IsInputKeyDown` _pcon %s)' % K(k) for k in keys) + ' false)'
def play(arr): return '(set `self.Nxt` (`|GetArrayItem` (`self.%s`) (mod (`self.Cyc`) (`KismetArrayLibrary.Array_Length` (`self.%s`))))) (`self.ZPlay`)' % (arr, arr)
def has(arr): return '(> (`KismetArrayLibrary.Array_Length` (`self.%s`)) 0)' % arr
def exit_with(arr): return '(set `self.Exiting` true) (set `self.Grid` false) (set `self.Chain` (`self.%s`)) (set `self.Idx` 0) (set `self.Skip` true)' % arr
DSL = r'''
(event `self.ReceiveTick`
  (params (DeltaSeconds))
  (bind _pcon (`GameplayStatics.GetPlayerController` 0))
  (bind _pc (`GameplayStatics.GetPlayerCharacter` 0))
  (if (`self.Busy`)
    (if (not (`self.Ending`))
      (if (not (`NavMovementComponent.IsFlying` (`Character.CharacterMovement` (`self.Who`))))
        (`CharacterMovementComponent.SetMovementMode` (`Character.CharacterMovement` (`self.Who`)) "MOVE_Flying" 0))
      (if (`Actor.GetActorEnableCollision` (`self.Who`))
        (`Actor.SetActorEnableCollision` (`self.Who`) false)))
    (if (> (`self.ShT`) 0.0)
      (bind _f (`KismetMathLibrary.FMin` 1.0 (/ DeltaSeconds (`self.ShT`))))
      (`Actor.K2_SetActorLocation` (`self.Who`) (+ (`Actor.K2_GetActorLocation` (`self.Who`)) (* (`self.Sh`) _f)) false true)
      (set `self.Sh` (* (`self.Sh`) (- 1.0 _f)))
      (set `self.ShT` (- (`self.ShT`) DeltaSeconds)))
    (if (`self.Ending`)
      (if (<= (`self.ShT`) 0.0)
        (`self.ZFinish`))
      (elif (`self.Grid`)
        (`self.ZGrid`)
        (else
          (`self.ZChain`))))
    (if (!= (`self.Who`) null)
      (bind _zd (- (`Actor.K2_GetActorLocation` (`self.Who`)) (`/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player.TZ_Loc` (cast `/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player` (`self.Who`)))))
      (if (< (`KismetMathLibrary.VSize` _zd) 150.0)
        (bind _zab (cast `/Game/Sphirus/Player/GASP/ABP_Sph_Body_GASP` (`SkeletalMeshComponent.GetAnimInstance` (`/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player.Manny` (cast `/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player` (`self.Who`))))))
        (set `/Game/Sphirus/Player/GASP/ABP_Sph_Body_GASP.LedgeTL` (+ (`/Game/Sphirus/Player/GASP/ABP_Sph_Body_GASP.LedgeTL` _zab) _zd) _zab)
        (set `/Game/Sphirus/Player/GASP/ABP_Sph_Body_GASP.LedgeTR` (+ (`/Game/Sphirus/Player/GASP/ABP_Sph_Body_GASP.LedgeTR` _zab) _zd) _zab)
        (set `/Game/Sphirus/Player/GASP/ABP_Sph_Body_GASP.FootTL` (+ (`/Game/Sphirus/Player/GASP/ABP_Sph_Body_GASP.FootTL` _zab) _zd) _zab)
        (set `/Game/Sphirus/Player/GASP/ABP_Sph_Body_GASP.FootTR` (+ (`/Game/Sphirus/Player/GASP/ABP_Sph_Body_GASP.FootTR` _zab) _zd) _zab)))
    (else
      (bind _pl (`Actor.K2_GetActorLocation` _pc))
      (bind _sl (`Actor.K2_GetActorLocation` self))
      (bind _fw (`Actor.GetActorForwardVector` self))
      (bind _d2 (`KismetMathLibrary.VSizeXY` (- _pl _sl)))
      (bind _dz (- (- (.z _pl) (`CapsuleComponent.GetScaledCapsuleHalfHeight` (`Character.CapsuleComponent` _pc))) (.z _sl)))
      (bind _face (`KismetMathLibrary.Dot_VectorVector` (`Actor.GetActorForwardVector` _pc) _fw))
      (bind _in (`KismetMathLibrary.Dot_VectorVector` (`Pawn.GetLastMovementInputVector` _pc) _fw))
      (bind _vf (`KismetMathLibrary.Dot_VectorVector` (`Actor.GetVelocity` _pc) _fw))
      (bind _near (and (< _d2 (`self.NatR`)) (and (> _dz -40.0) (< _dz 60.0))))
      (set `self.Hold` (`KismetMathLibrary.SelectFloat` (+ (`self.Hold`) DeltaSeconds) 0.0 (and (== (`self.Trig`) 2) (and _near (and (> _in 0.6) (> _face 0.5))))))
      (if (or (and (or (`PlayerController.WasInputKeyJustPressed` _pcon (struct :`KeyName` "LeftMouseButton")) (`PlayerController.WasInputKeyJustPressed` _pcon (struct :`KeyName` "Gamepad_FaceButton_Left"))) (< (`KismetMathLibrary.VSize` (- _pl _sl)) (`self.Radius`)))
              (or (and (== (`self.Trig`) 1) (and (or (`PlayerController.WasInputKeyJustPressed` _pcon (struct :`KeyName` "SpaceBar")) (`PlayerController.WasInputKeyJustPressed` _pcon (struct :`KeyName` "Gamepad_FaceButton_Bottom"))) (and _near (and (> _face 0.6) (or (> _in 0.3) (> _vf 60.0))))))
                  (or (> (`self.Hold`) 0.2)
                      (and (== (`self.Trig`) 3) (and (`NavMovementComponent.IsFalling` (`Character.CharacterMovement` _pc)) (and (< _d2 (`self.NatR`)) (and (> _vf 0.0) (and (> _dz -130.0) (< _dz 90.0)))))))))
        (set `self.Hold` 0.0)
        (set `self.Busy` true)
        (set `self.Who` _pc)
        (`Actor.AddTickPrerequisiteActor` self _pc)
        (`Actor.AddTickPrerequisiteComponent` self (`Character.CharacterMovement` _pc))
        (set `/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player.TZ_Grip` (`self.Grip`) (cast `/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player` _pc))
        (set `/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player.TZ_FootWall` (`self.FootWall`) (cast `/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player` _pc))
        (set `/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player.TZ_SnapP` (`self.SnapP`) (cast `/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player` _pc))
        (set `/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player.TZ_SnapO` 1.0 (cast `/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player` _pc))
        (set `/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player.TZ_SnapZ0` (+ (.z (`self.K2_GetActorLocation`)) (`self.SnapZ`)) (cast `/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player` _pc))
        (`ActorComponent.AddTickPrerequisiteActor` (`Character.Mesh` _pc) self)
        (set `self.Idx` 0)
        (set `self.Exiting` false)
        (set `self.Grid` false)
        (set `self.Ending` false)
        (set `self.Skip` true)
        (set `self.Prev` null)
        (set `self.ShT` 0.0)
        (set `self.Sh` (`KismetMathLibrary.MakeVector` 0.0 0.0 0.0))
        (set `self.Chain` (`self.Steps`))
        (set `/Game/Sphirus/Player/Camera/AC_Sph_Camera.TravKind` (`self.CamKind`) (`/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player.SphCamera` (cast `/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player` _pc)))
        (`Controller.SetIgnoreMoveInput` _pcon true)
        (`Character.UnCrouch` _pc)
        (set `self.Pre` (- (+ _sl (`KismetMathLibrary.MakeVector` 0.0 0.0 (`CapsuleComponent.GetScaledCapsuleHalfHeight` (`Character.CapsuleComponent` _pc)))) _pl))
        (`Actor.K2_SetActorRotation` _pc (`Actor.K2_GetActorRotation` self) true)
        (`Actor.SetActorEnableCollision` _pc false)
        (`CharacterMovementComponent.SetMovementMode` (`Character.CharacterMovement` _pc) "MOVE_Flying" 0)
        (if (!= (`self.Partner`) null)
          (`SkeletalMeshComponent.PlayAnimation` (`SkeletalMeshActor.SkeletalMeshComponent` (`self.Partner`)) (`self.PartnerAnim`) false))))))

(event `ZPlay`
  (bind _loc (`Actor.K2_GetActorLocation` (`self.Who`)))
  (bind _rot (`Actor.K2_GetActorRotation` (`self.Who`)))
  (bind _i (`KismetArrayLibrary.Array_Find` (`self.FixK`) (`KismetStringLibrary.Concat_StrStr` (`KismetStringLibrary.Concat_StrStr` (`KismetSystemLibrary.GetObjectName` (`self.Prev`)) ">") (`KismetSystemLibrary.GetObjectName` (`self.Nxt`)))))
  (bind _j (`KismetArrayLibrary.Array_Find` (`self.TravK`) (`KismetSystemLibrary.GetObjectName` (`self.Prev`))))
  (set `self.Sh` (`KismetMathLibrary.MakeVector` 0.0 0.0 0.0))
  (if (and (>= _j 0) (!= (`self.Prev`) null))
    (set `self.Sh` (`KismetMathLibrary.ClampVectorSize` (- (+ (`self.P0`) (`KismetMathLibrary.GreaterGreater_VectorRotator` (`|GetArrayItem` (`self.TravV`) _j) (`self.R0`))) _loc) 0.0 45.0)))
  (if (>= _i 0)
    (set `self.Sh` (+ (`self.Sh`) (`KismetMathLibrary.GreaterGreater_VectorRotator` (`|GetArrayItem` (`self.FixV`) _i) _rot))))
  (set `self.Sh` (+ (`self.Sh`) (`self.Pre`)))
  (set `self.Pre` (`KismetMathLibrary.MakeVector` 0.0 0.0 0.0))
  (set `self.P0` (+ _loc (`self.Sh`)))
  (set `self.R0` _rot)
  (set `self.Skip` false)
  (bind _f0 (`KismetMathLibrary.FMin` 1.0 (/ (`GameplayStatics.GetWorldDeltaSeconds`) (`KismetMathLibrary.FMax` 0.001 (`self.BT`)))))
  (`Actor.K2_SetActorLocation` (`self.Who`) (+ _loc (* (`self.Sh`) _f0)) false true)
  (set `self.Sh` (* (`self.Sh`) (- 1.0 _f0)))
  (set `self.ShT` (- (`self.BT`) (`GameplayStatics.GetWorldDeltaSeconds`)))
  (`Character.PlayAnimMontage` (`self.Who`) (`self.Nxt`) 1.0 "None")
  (if (>= _i 0)
    (if (> (`|GetArrayItem` (`self.FixT`) _i) 0.01)
      (`AnimInstance.Montage_SetPosition` (`SkeletalMeshComponent.GetAnimInstance` (`Character.Mesh` (`self.Who`))) (`self.Nxt`) (`|GetArrayItem` (`self.FixT`) _i))
      (set `self.P0` (- (`self.P0`) (`KismetMathLibrary.GreaterGreater_VectorRotator` (`|GetArrayItem` (`self.FixS`) _i) _rot)))))
  (set `self.Prev` (`self.Nxt`)))

(event `ZChain`
  (bind _m (`Character.GetCurrentMontage` (`self.Who`)))
  (bind _ai (`SkeletalMeshComponent.GetAnimInstance` (`Character.Mesh` (`self.Who`))))
  (if (or (`self.Skip`) (or (== _m null) (>= (`AnimInstance.Montage_GetPosition` _ai _m) (- (`AnimSequenceBase.GetPlayLength` _m) 0.02))))
    (if (< (`self.Idx`) (`KismetArrayLibrary.Array_Length` (`self.Chain`)))
      (set `self.Nxt` (`|GetArrayItem` (`self.Chain`) (`self.Idx`)))
      (set `self.Idx` (+ (`self.Idx`) 1))
      (`self.ZPlay`)
      (else
        (if (and (== (`self.Mode`) 1) (not (`self.Exiting`)))
          (set `self.PX` 0)
          (set `self.PY` 0)
          (set `self.Cyc` 0)
          (set `self.Grid` true)
          (else
            (bind _j (`KismetArrayLibrary.Array_Find` (`self.TravK`) (`KismetSystemLibrary.GetObjectName` (`self.Prev`))))
            (if (and (>= _j 0) (!= (`self.Prev`) null))
              (`Actor.K2_SetActorLocation` (`self.Who`) (+ (`Actor.K2_GetActorLocation` (`self.Who`)) (`KismetMathLibrary.ClampVectorSize` (- (+ (`self.P0`) (`KismetMathLibrary.GreaterGreater_VectorRotator` (`|GetArrayItem` (`self.TravV`) _j) (`self.R0`))) (+ (`Actor.K2_GetActorLocation` (`self.Who`)) (`self.Sh`))) 0.0 45.0)) false true))
            (`self.ZEnd`)))))))

(event `ZNext`
  (`self.ZChain`))

(event `ZEnd`
  (if (not (`self.Ending`))
    (bind _k (`KismetArrayLibrary.Array_Find` (`self.FixK`) (`KismetStringLibrary.Concat_StrStr` (`KismetSystemLibrary.GetObjectName` (`self.Prev`)) ">END")))
    (if (>= _k 0)
      (set `self.Sh` (+ (`self.Sh`) (`KismetMathLibrary.GreaterGreater_VectorRotator` (`|GetArrayItem` (`self.FixV`) _k) (`Actor.K2_GetActorRotation` (`self.Who`))))))
    (set `self.ShT` 0.2)
    (set `self.Ending` true)
    (set `self.Grid` false)
    (`Character.StopAnimMontage` (`self.Who`) null)))

(event `ZFinish`
  (`Actor.K2_SetActorLocation` (`self.Who`) (+ (`Actor.K2_GetActorLocation` (`self.Who`)) (`KismetMathLibrary.MakeVector` 0.0 0.0 10.0)) false true)
  (set `self.Grid` false)
  (set `self.Exiting` false)
  (set `self.Ending` false)
  (set `self.Prev` null)
  (set `self.ShT` 0.0)
  (set `self.Sh` (`KismetMathLibrary.MakeVector` 0.0 0.0 0.0))
  (`Actor.SetActorEnableCollision` (`self.Who`) true)
  (`CharacterMovementComponent.SetMovementMode` (`Character.CharacterMovement` (`self.Who`)) "MOVE_Walking" 0)
  (`ActorComponent.RemoveTickPrerequisiteActor` (`Character.Mesh` (`self.Who`)) self)
  (`Actor.RemoveTickPrerequisiteActor` self (`self.Who`))
  (`Actor.RemoveTickPrerequisiteComponent` self (`Character.CharacterMovement` (`self.Who`)))
  (set `/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player.TZ_Grip` 0.0 (cast `/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player` (`self.Who`)))
  (set `/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player.TZ_FootWall` 0.0 (cast `/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player` (`self.Who`)))
  (set `/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player.TZ_SnapP` 0.0 (cast `/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player` (`self.Who`)))
  (`Controller.ResetIgnoreMoveInput` (`GameplayStatics.GetPlayerController` 0))
  (set `/Game/Sphirus/Player/Camera/AC_Sph_Camera.TravKind` 0 (`/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player.SphCamera` (cast `/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player` (`self.Who`))))
  (set `self.Busy` false))

(event `ZGrid`
  (bind _pcon (`GameplayStatics.GetPlayerController` 0))
  (bind _m (`Character.GetCurrentMontage` (`self.Who`)))
  (bind _ai (`SkeletalMeshComponent.GetAnimInstance` (`Character.Mesh` (`self.Who`))))
  (bind _done (or (== _m null) (>= (`AnimInstance.Montage_GetPosition` _ai _m) (- (`AnimSequenceBase.GetPlayLength` _m) 0.02))))
  (if DROP
    (`self.ZEnd`)
    (elif (or _done (== _m (`self.MIdle`)))
    (bind _hp (cast `/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player` (`self.Who`)))
    (bind _ri (`/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player.GR_RawIn` _hp))
    (bind _ly (`KismetMathLibrary.Dot_VectorVector` _ri (`KismetMathLibrary.GetForwardVector` (`KismetMathLibrary.MakeRotator` 0.0 0.0 (.yaw (`Controller.GetControlRotation` _pcon))))))
    (bind _lx (`KismetMathLibrary.Dot_VectorVector` _ri (`Actor.GetActorRightVector` (`self.Who`))))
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
                EXIT_T
                (elif _done
                  (set `self.Nxt` (`self.MIdle`))
                  (`self.ZPlay`))))
            (elif (or DOWN (< _ly -0.5))
              (if (and (> (`self.PY`) 0) HAS_D)
                PLAY_D
                (set `self.PY` (- (`self.PY`) 1))
                (set `self.Cyc` (+ (`self.Cyc`) 1))
                (elif HAS_B
                  EXIT_B
                  (else
                    (`self.ZEnd`))))
              (elif _done
                (set `self.Nxt` (`self.MIdle`))
                (`self.ZPlay`)))))))))
'''
for k, v in {'DROP': down('Q', 'Gamepad_FaceButton_Top'), 'RIGHT': 'false', 'LEFT': 'false', 'UP': 'false', 'DOWN': 'false',
             'HAS_R': has('MRight'), 'HAS_L': has('MLeft'), 'HAS_U': has('MUp'), 'HAS_D': has('MDown'), 'HAS_T': has('MTop'), 'HAS_B': has('MBottom'),
             'PLAY_R': play('MRight'), 'PLAY_L': play('MLeft'), 'PLAY_U': play('MUp'), 'PLAY_D': play('MDown'), 'EXIT_T': exit_with('MTop'), 'EXIT_B': exit_with('MBottom')}.items():
    DSL = DSL.replace(k, v)
if '--write' in sys.argv:
    w = T('BlueprintToolsets.BlueprintDslToolset.Write', {'assetPath': PA, 'scope': '', 'dsl': DSL})
    print('WRITE', ('ok ' + str(w.get('content', {}).get('returnValue', {}).get('warnings', ''))[:600]) if not w.get('isError') else str(w)[:3000])
    print('COMPILE', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:300])
if '--data' in sys.argv:
    d = json.load(open(r'C:\Users\berat\Documents\Unreal Projects\sphirus_UE59\Saved\UE59Work\anat\zone_data.json'))
    code = '\n'.join([
        'import unreal as u, json',
        'd = json.loads(%r)' % json.dumps(d),
        'bp = u.load_asset(%r); cdo = u.get_default_object(bp.generated_class())' % PA,
        "fk = sorted(d['fix']); tk = sorted(d['trav'])",
        "cdo.set_editor_property('FixK', fk); cdo.set_editor_property('FixV', [u.Vector(*d['fix'][k]) for k in fk])",
        "cdo.set_editor_property('FixT', [float(d.get('fixt', {}).get(k, 0.0)) for k in fk]); cdo.set_editor_property('FixS', [u.Vector(*d.get('fixs', {}).get(k, [0, 0, 0])) for k in fk])",
        "cdo.set_editor_property('TravK', tk); cdo.set_editor_property('TravV', [u.Vector(*d['trav'][k]) for k in tk]); cdo.set_editor_property('BT', 0.1); cdo.set_editor_property('NatR', 75.0)",
        'bp.modify()',
        "str((len(cdo.get_editor_property('FixK')), len(cdo.get_editor_property('TravV')), cdo.get_editor_property('BT')))"])
    r = umcp.tool('call_tool', {'toolset_name': 'editor_toolset.toolsets.python_scripting.PythonScriptingTools', 'tool_name': 'execute_python', 'arguments': {'script': {'language': 'Python', 'content': code}}})
    print('DATA', str(r)[:300])

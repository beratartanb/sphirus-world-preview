# m_l01_mcp.py: BP_Sph_LabEnv (one instance in L_Sph_TraversalLab): while the player is in the lab (z < LabZ) the house world's height fog
# (exponential fog is unbounded and grows denser downwards -> white-out at z -20000) is hidden IN GAME ONLY; restored when the player leaves.
# No house asset change. Create + variables (--create), then graph (--write); save between.
import sys
sys.path.insert(0, r'C:\Users\berat\Documents\Unreal Projects\sphirus_UE59\Tools\ClaudeUnreal_20261105'); import umcp; umcp.init(); umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
D = '/Game/Sphirus/Player/Traversal/Zones'; N = 'BP_Sph_LabEnv'; PA = D + '/' + N; BP = PA + '.' + N; B = {'blueprint': {'refPath': BP}}
if '--create' in sys.argv:
    print('CREATE', str(T('BlueprintToolsets.BlueprintToolset.Create', {'folderPath': D, 'assetName': N, 'assetType': {'refPath': '/Script/Engine.Actor'}}))[:160])
    print('V', str(T('BlueprintToolsets.BlueprintToolset.AddVariable', dict(B, name='LabZ', typeName='float')))[:120])
    print('V', str(T('BlueprintToolsets.BlueprintToolset.AddVariable', dict(B, name='InLab', typeName='bool')))[:120])
    print('IE', str(T('BlueprintToolsets.BlueprintToolset.SetVariableInstanceEditable', dict(B, variableName='LabZ', bInstanceEditable=True)))[:120])
if '--write' in sys.argv:
    DSL = r'''
(event `self.ReceiveTick`
  (params (DeltaSeconds))
  (bind _z (.z (`Actor.K2_GetActorLocation` (`GameplayStatics.GetPlayerCharacter` 0))))
  (bind _in (< _z (`self.LabZ`)))
  (if (!= _in (`self.InLab`))
    (set `self.InLab` _in)
    (bind _fogs (`GameplayStatics.GetAllActorsOfClass` "/Script/Engine.ExponentialHeightFog"))
    (for _f _fogs
      (`Actor.SetActorHiddenInGame` _f _in))))
'''
    print('WRITE', str(T('BlueprintToolsets.BlueprintDslToolset.Write', {'assetPath': PA, 'scope': '', 'dsl': DSL}))[:1500])
    print('COMPILE', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:300])

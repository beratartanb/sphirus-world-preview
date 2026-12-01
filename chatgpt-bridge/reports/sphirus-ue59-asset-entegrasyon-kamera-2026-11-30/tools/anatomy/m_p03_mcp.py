# m_p03_mcp.py (2026-12-01): BP_HybridA_Player - PS_CrouchK: the posture servo weight while crouched (was a literal 1.0).
# Measured (c0/c1): crouched, the servo turns the forearms 25-30 deg and the hands 35-40 deg away from the clip (arms flared out, wrists bent).
import sys
sys.path.insert(0, r'C:\Users\berat\Documents\Unreal Projects\sphirus_UE59\Tools\ClaudeUnreal_20261105'); import umcp; umcp.init(); umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
PA = '/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player'; BP = PA + '.BP_HybridA_Player'; BQ = chr(96)
def q(s): return s.replace("'", BQ)
if '--vars' in sys.argv:
    print(str(T('BlueprintToolsets.BlueprintToolset.AddVariable', {'blueprint': {'refPath': BP}, 'name': 'PS_CrouchK', 'typeName': 'float'}))[:100])
    print('COMPILE', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:200]); sys.exit(0)
scope = 'EventGraph/GR_Posture'
r = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': scope}); rv = r['content']['returnValue']; d = rv['dsl']
lines = [l for l in d.split('\n') if q("(set 'self.PS_LocoK' ") in l]; assert len(lines) == 1; old = lines[0]
if 'PS_CrouchK' in old: print('P03 already'); sys.exit(0)
o = q("('KismetMathLibrary.SelectFloat' 1.0 ('KismetMathLibrary.MapRangeClamped' ('KismetMathLibrary.VSizeXY' ('self.GetVelocity')) ('self.PS_LocoV0')"); assert old.count(o) == 1, old.count(o)
n = q("('KismetMathLibrary.SelectFloat' ('KismetMathLibrary.SelectFloat' ('self.PS_CrouchK') 1.0 ('NavMovementComponent.IsCrouching' ('self.CharacterMovement'))) ('KismetMathLibrary.MapRangeClamped' ('KismetMathLibrary.VSizeXY' ('self.GetVelocity')) ('self.PS_LocoV0')")
r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rv['revision'], 'scope': scope, 'edits': [{'oldString': old, 'newString': old.replace(o, n)}]})
print('P03', 'ok' if not (isinstance(r2, dict) and r2.get('isError')) else str(r2)[:900])
print('P03 COMPILE', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:300])

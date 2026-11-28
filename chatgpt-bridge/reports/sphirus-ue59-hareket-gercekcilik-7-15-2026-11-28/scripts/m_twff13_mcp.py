# m_twff13_mcp.py (MCP, in-memory): feed-forward humeral external rotation by gait (2026-11-28, user: "koşu yürüme gibi şeylerde sol kolu
# bazen tutarsız sallıyor ... sağ kolda"). The reactive clearance servo (CA_L/R -> twist + abduction) fired at different strides with different
# strength -> stride-to-stride hand sd sprint L 3.75 -> 5.65 cm, lateral range 7.9 -> 16.5 cm. Now each tick AT_Z / ATR_Z (static twist channel
# of m_armtw13, subtracted on VI_Arm Z = external rotation) = moving-on-ground weight x (MapRange(speed 80..250 -> 0..TWF_W) + MapRange(speed
# 250..450 -> 0..TWF_J - TWF_W)), eased with TWF_K /s; the servo stays as a small backup (defaults retuned).
import json, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'ClaudeUnreal_20261105')); import umcp; umcp.init()
umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
NL = chr(10); PA = '/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player'; BP = PA + '.BP_HybridA_Player'
have = json.dumps(T('BlueprintToolsets.BlueprintToolset.ListVariables', {'blueprint': {'refPath': BP}}))
for n in ('TWF_W', 'TWF_J', 'TWF_K'):
    if '"%s"' % n not in have:
        T('BlueprintToolsets.BlueprintToolset.AddVariable', {'blueprint': {'refPath': BP}, 'name': n, 'typeName': 'float'}); T('BlueprintToolsets.BlueprintToolset.SetVariableInstanceEditable', {'blueprint': {'refPath': BP}, 'variableName': n, 'bInstanceEditable': True})
T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False})
r = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': ''}); rv = r['content']['returnValue']; L = rv['dsl'].split(NL)
if any('TWF_W`' in x for x in L): print('TWFF already'); sys.exit()
K = lambda f: '`KismetMathLibrary.%s`' % f
SP = '(%s (`self.GetVelocity`))' % K('VSizeXY')
FF = ('(* (%s 1.0 0.0 (`NavMovementComponent.IsMovingOnGround` (`self.CharacterMovement`))) (+ (%s %s 80.0 250.0 0.0 (`self.TWF_W`)) (%s %s 250.0 450.0 0.0 (- (`self.TWF_J`) (`self.TWF_W`)))))'
      % (K('SelectFloat'), K('MapRangeClamped'), SP, K('MapRangeClamped'), SP))
a = [i for i, x in enumerate(L) if x.strip().startswith('(set `self.CA_SL` ')]; assert len(a) == 1, a
x = L[a[0]]; ind = x[:len(x) - len(x.lstrip())]
add = [ind + '(set `self.AT_Z` (* -1.0 (%s (* -1.0 (`self.AT_Z`)) %s (`self.GR_PDt`) (`self.TWF_K`))))' % (K('FInterpTo'), FF), ind + '(set `self.ATR_Z` (`self.AT_Z`))']
r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rv['revision'], 'scope': '', 'edits': [{'oldString': x, 'newString': x + NL + NL.join(add)}]})
print('TWFF', 'ok' if not (isinstance(r2, dict) and r2.get('isError')) else str(r2)[:2500], str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:200])

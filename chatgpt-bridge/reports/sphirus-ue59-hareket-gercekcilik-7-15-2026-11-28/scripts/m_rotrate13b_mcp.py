# m_rotrate13b_mcp.py (MCP, in-memory; after m_rotrate13): the GASP parent writes RotationRate yaw -1 in its PreCMCTick event (AC_PreCMCTick
# delegate, bound at possession, runs after the pawn tick and before the CMC), so a write in ReceiveTick is overwritten. Now ReceiveTick binds
# GR_RotRatePre to the same delegate once (bound after the parent -> runs after it); GR_RotRatePre replaces the instant ground rate with
# GR_RotRate (deg/s, 0 = off) unless back-pedalling or airborne.
import json, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'ClaudeUnreal_20261105')); import umcp; umcp.init()
umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
NL = chr(10); PA = '/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player'; BP = PA + '.BP_HybridA_Player'
have = json.dumps(T('BlueprintToolsets.BlueprintToolset.ListVariables', {'blueprint': {'refPath': BP}}))
if '"GR_RRBound"' not in have: T('BlueprintToolsets.BlueprintToolset.AddVariable', {'blueprint': {'refPath': BP}, 'name': 'GR_RRBound', 'typeName': 'bool'})
T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False})
r = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': ''}); rv = r['content']['returnValue']; L = rv['dsl'].split(NL)
if any('GR_RotRatePre' in x for x in L): print('ROTRATEB already'); sys.exit()
i = [k for k, x in enumerate(L) if x.strip() == '(if (and (> (`self.GR_RotRate`) 0.0) (not (`self.GR_Back`)))'][0]
old = L[i] + NL + L[i + 1]; ind = L[i][:len(L[i]) - len(L[i].lstrip())]
new = (ind + '(if (not (`self.GR_RRBound`))' + NL + ind + '  (add `/Game/Blueprints/AC_PreCMCTick.Tick` (`self.AC_PreCMCTick`) (`|CreateDelegate` :!event `GR_RotRatePre`)))' + NL
       + ind + '(set `self.GR_RRBound` true)')
j = [k for k, x in enumerate(L) if x.startswith('(event `GR_Posture`')][0]
ev = ('(event `GR_RotRatePre`' + NL + '  (if (and (and (> (`self.GR_RotRate`) 0.0) (not (`self.GR_Back`))) (`NavMovementComponent.IsMovingOnGround` (`self.CharacterMovement`)))' + NL
      + '    (set `CharacterMovementComponent.RotationRate` (`KismetMathLibrary.MakeRotator` 0.0 0.0 (`self.GR_RotRate`)) (`self.CharacterMovement`))))')
edits = [{'oldString': old, 'newString': new}, {'oldString': L[j], 'newString': ev + NL + L[j]}]
r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rv['revision'], 'scope': '', 'edits': edits})
print('ROTRATEB', 'ok' if not (isinstance(r2, dict) and r2.get('isError')) else str(r2)[:3000], str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:300])

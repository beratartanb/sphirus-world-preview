# m_r24c_mcp.py (MCP, in-memory; --vars first): round 24 wall-press palm axes. After c_palmorder24 moved the palm ModifyBone nodes after
# the hand IK, the palm rotation reached the hand for the first time and showed the real visible-hand axes (d2024g_press): finger = local X
# (left +X, right -X, mirrored), palm normal = local Y (left -Y, right +Y). The expression treated Y as the finger axis (calibrated while
# the IK overwrote it). Now MakeRotFromXY(X = finger direction x side, Y = wall normal x side) with EN_PX +1, EN_PY +1, and the finger
# direction follows the forearm on the wall: (elbow -> target) projected on the wall + EN_FUp x EN_F up (was shoulder + 400 up).
import json, sys, os
VARS = '--vars' in sys.argv; HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'ClaudeUnreal_20261105')); import umcp; umcp.init(); umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
NL = chr(10); BQ = chr(96); PA = '/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player'; BP = PA + '.BP_HybridA_Player'
if VARS:
    have = json.dumps(T('BlueprintToolsets.BlueprintToolset.ListVariables', {'blueprint': {'refPath': BP}}))
    if '"EN_FUp"' not in have:
        T('BlueprintToolsets.BlueprintToolset.AddVariable', {'blueprint': {'refPath': BP}, 'name': 'EN_FUp', 'typeName': 'float'})
        T('BlueprintToolsets.BlueprintToolset.SetVariableInstanceEditable', {'blueprint': {'refPath': BP}, 'variableName': 'EN_FUp', 'bInstanceEditable': True})
    print('VARS', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:120]); sys.exit()
rv = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': ''})['content']['returnValue']; d = rv['dsl']; L = d.split(NL)
if 'self.EN_FUp' + BQ in d: print('R24C already'); sys.exit()
edits = []
for s in ('R', 'L'):
    pre = '(set %s/Game/Sphirus/Player/GASP/ABP_Sph_Body_GASP.Palm%s%s ' % (BQ, s, BQ)
    m = [x for x in L if x.strip().startswith(pre)]; assert len(m) == 1; o = m[0]
    yx = BQ + 'KismetMathLibrary.MakeRotFromYX' + BQ; a = '"upperarm_%s"' % s.lower(); b = '(* 400.0 (%sself.EN_F%s))' % (BQ, BQ)
    assert o.count(a) == 2 and o.count(b) == 2 and o.count(yx) >= 1, (o.count(a), o.count(b), o.count(yx))
    n = o.replace(yx, BQ + 'KismetMathLibrary.MakeRotFromXY' + BQ, 1).replace(a, '"lowerarm_%s"' % s.lower()).replace(b, '(* (%sself.EN_FUp%s) (%sself.EN_F%s))' % (BQ, BQ, BQ, BQ))
    assert d.count(o) == 1; edits.append({'oldString': o, 'newString': n})
r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rv['revision'], 'scope': '', 'edits': edits})
print('EDIT', 'ok' if not (isinstance(r2, dict) and r2.get('isError')) else str(r2)[:1500])
print('R24C', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:300])

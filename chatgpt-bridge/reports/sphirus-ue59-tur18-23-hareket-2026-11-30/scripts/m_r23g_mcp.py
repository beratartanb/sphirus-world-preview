# m_r23g_mcp.py (MCP, in-memory; --vars first): round 23 wall-press wrist. palm21 on d20k_press: fingers straight up (finger direction =
# shoulder->target projected on the wall + 400 cm x EN_F up = always vertical) while the forearm points into the wall -> wrist bend 81-93
# deg, palm only 0.6-weighted. A real two-hand palm press has the fingers along the forearm's projection on the wall (up and slightly
# inward), wrist extension ~45-60 deg. Finger direction now = (elbow -> target) projected on the wall + EN_FUp x EN_F up
# (EN_FUp 400 = old bias); the shoulder reference becomes the elbow (lowerarm_*).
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
for s in ('R', 'L'):
    rv = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': ''})['content']['returnValue']; d = rv['dsl']
    if 'self.EN_FUp' + BQ in d and s == 'R': print('R23G already'); sys.exit()
    pre = '(set %s/Game/Sphirus/Player/GASP/ABP_Sph_Body_GASP.Palm%s%s ' % (BQ, s, BQ)
    m = [x for x in d.split(NL) if x.strip().startswith(pre)]; assert len(m) == 1, (s, len(m)); o = m[0]
    a, b = '"upperarm_%s"' % s.lower(), '(* 400.0 (%sself.EN_F%s))' % (BQ, BQ); assert o.count(a) == 2 and o.count(b) == 2, (o.count(a), o.count(b))
    n = o.replace(a, '"lowerarm_%s"' % s.lower()).replace(b, '(* (%sself.EN_FUp%s) (%sself.EN_F%s))' % (BQ, BQ, BQ, BQ)); assert d.count(o) == 1
    r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rv['revision'], 'scope': '', 'edits': [{'oldString': o, 'newString': n}]})
    print('EDIT', s, 'ok' if not (isinstance(r2, dict) and r2.get('isError')) else str(r2)[:1500])
print('R23G', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:300])

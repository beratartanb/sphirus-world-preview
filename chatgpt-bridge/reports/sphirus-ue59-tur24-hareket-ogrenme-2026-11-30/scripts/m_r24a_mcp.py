# m_r24a_mcp.py (MCP, in-memory; --vars first): foot-compensation band literals 250..350 (m_r23k) -> variables FT_V0 / FT_V1 so the
# band can be measured without further graph edits (round 24: the visible body shows the driver's previous pose at the moved capsule,
# so target + v x dt is in theory right at every speed; round 23 rejected it at walk with an ankle-based slide metric).
import json, sys, os
VARS = '--vars' in sys.argv; HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'ClaudeUnreal_20261105')); import umcp; umcp.init(); umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
NL = chr(10); BQ = chr(96); PA = '/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player'; BP = PA + '.BP_HybridA_Player'
if VARS:
    have = json.dumps(T('BlueprintToolsets.BlueprintToolset.ListVariables', {'blueprint': {'refPath': BP}}))
    for n in ('FT_V0', 'FT_V1'):
        if '"%s"' % n not in have:
            T('BlueprintToolsets.BlueprintToolset.AddVariable', {'blueprint': {'refPath': BP}, 'name': n, 'typeName': 'float'})
            T('BlueprintToolsets.BlueprintToolset.SetVariableInstanceEditable', {'blueprint': {'refPath': BP}, 'variableName': n, 'bInstanceEditable': True})
    print('VARS', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:120]); sys.exit()
rv = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': ''})['content']['returnValue']; d = rv['dsl']; L = d.split(NL)
old = '(%sKismetMathLibrary.VSizeXY%s (%sself.GetVelocity%s)) 250.0 350.0 0.0 1.0)' % (BQ, BQ, BQ, BQ)
new = '(%sKismetMathLibrary.VSizeXY%s (%sself.GetVelocity%s)) (%sself.FT_V0%s) (%sself.FT_V1%s) 0.0 1.0)' % (BQ, BQ, BQ, BQ, BQ, BQ, BQ, BQ)
edits = []
for s in ('R', 'L'):
    pre = '(set %s/Game/Sphirus/Player/GASP/ABP_Sph_Body_GASP.FootT%s%s ' % (BQ, s, BQ)
    m = [x for x in L if x.strip().startswith(pre)]; assert len(m) == 1 and m[0].count(old) == 1, (s, len(m)); assert d.count(m[0]) == 1
    edits.append({'oldString': m[0], 'newString': m[0].replace(old, new)})
r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rv['revision'], 'scope': '', 'edits': edits})
print('EDIT', 'ok' if not (isinstance(r2, dict) and r2.get('isError')) else str(r2)[:1500])
print('R24A', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:300])

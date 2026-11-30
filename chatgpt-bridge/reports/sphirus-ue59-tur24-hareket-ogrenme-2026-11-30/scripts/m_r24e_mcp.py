# m_r24e_mcp.py (MCP, in-memory; --vars first): round 24 climb. d2024k_climb360: from a STANDSTILL the character jumped and got two
# wall-step velocity kicks (WR_Vz 340 cm/s each: z 102 -> 179 -> 231) before the ledge catch = the user's "climbs half the wall by
# itself"; hands 15 cm and the right calf 13 cm went into the wall during those steps. Wall steps convert approach momentum - without a
# run-up they are not physical. Gate: recent peak planar speed TR_SpPk >= WR_VMin. A wall out of reach from a standstill is refused.
import json, sys, os
VARS = '--vars' in sys.argv; HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'ClaudeUnreal_20261105')); import umcp; umcp.init(); umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
NL = chr(10); BQ = chr(96); PA = '/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player'; BP = PA + '.BP_HybridA_Player'
if VARS:
    have = json.dumps(T('BlueprintToolsets.BlueprintToolset.ListVariables', {'blueprint': {'refPath': BP}}))
    if '"WR_VMin"' not in have:
        T('BlueprintToolsets.BlueprintToolset.AddVariable', {'blueprint': {'refPath': BP}, 'name': 'WR_VMin', 'typeName': 'float'})
        T('BlueprintToolsets.BlueprintToolset.SetVariableInstanceEditable', {'blueprint': {'refPath': BP}, 'variableName': 'WR_VMin', 'bInstanceEditable': True})
    print('VARS', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:120]); sys.exit()
rv = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': ''})['content']['returnValue']; d = rv['dsl']; L = d.split(NL)
if 'self.WR_VMin' + BQ in d: print('R24E already'); sys.exit()
key = '(> (%sself.WR_On%s) 0.5)' % (BQ, BQ)
m = [x for x in L if x.strip().startswith('(if ') and key in x and 'self.WR_Cnt' in x]; assert len(m) == 1, len(m); o = m[0]
n = o.replace(key, '(and %s (>= (%sself.TR_SpPk%s) (%sself.WR_VMin%s)))' % (key, BQ, BQ, BQ, BQ), 1); assert d.count(o) == 1
r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rv['revision'], 'scope': '', 'edits': [{'oldString': o, 'newString': n}]})
print('EDIT', 'ok' if not (isinstance(r2, dict) and r2.get('isError')) else str(r2)[:1500])
print('R24E', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:300])

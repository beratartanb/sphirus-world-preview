# m_r21c_mcp.py (MCP, in-memory; --vars first, then the edit): hang effort. After an air catch the climb started as soon as the hang idle
# began (LG_IdleT 0.25 s, d20k_climb230: catch 1.33 -> climb 1.56) - user: "duvara çok atletik çıkıyor, biraz daha çalışarak zor çıksın".
# The climb input is accepted only after LG_ClimbMin s on the ledge (max with the braced-route gate).
import json, sys, os
VARS = '--vars' in sys.argv; HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'ClaudeUnreal_20261105')); import umcp; umcp.init(); umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
NL = chr(10); BQ = chr(96); PA = '/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player'; BP = PA + '.BP_HybridA_Player'
if VARS:
    have = json.dumps(T('BlueprintToolsets.BlueprintToolset.ListVariables', {'blueprint': {'refPath': BP}}))
    for n in ('LG_ClimbMin', 'SZ_Min'):
        if '"%s"' % n not in have:
            T('BlueprintToolsets.BlueprintToolset.AddVariable', {'blueprint': {'refPath': BP}, 'name': n, 'typeName': 'float'})
            T('BlueprintToolsets.BlueprintToolset.SetVariableInstanceEditable', {'blueprint': {'refPath': BP}, 'variableName': n, 'bInstanceEditable': True})
    print('VARS', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:120]); sys.exit()
def S(v): return '(' + BQ + 'self.' + v + BQ + ')'
rv = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': ''})['content']['returnValue']; d = rv['dsl']; L = d.split(NL)
if 'self.LG_ClimbMin' + BQ in d: print('R21C already'); sys.exit()
old = '(> %s %s)' % (S('LG_T'), S('BR_Gate'))
m = [x for x in L if old in x and S('LG_Room') in x]; assert len(m) == 1, len(m); line = m[0]; assert d.count(line) == 1
new = line.replace(old, '(> %s (%sKismetMathLibrary.FMax%s %s %s))' % (S('LG_T'), BQ, BQ, S('BR_Gate'), S('LG_ClimbMin')))
# step smoothing: the 2 cm pop threshold also caught floor-snap noise on flat ground (sprint head jitter p95 2.2 -> 6.0) -> SZ_Min
z = [x for x in L if x.strip().startswith('(set %sself.SZ_Off%s ' % (BQ, BQ))]; assert len(z) == 1, len(z); z = z[0]; assert z.count(') 2.0) (<') == 1 and d.count(z) == 1, z.count(') 2.0) (<')
r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rv['revision'], 'scope': '', 'edits': [{'oldString': line, 'newString': new}, {'oldString': z, 'newString': z.replace(') 2.0) (<', ') %s) (<' % S('SZ_Min'))}]})
print('EDIT', 'ok' if not (isinstance(r2, dict) and r2.get('isError')) else str(r2)[:2000])
print('R21C', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:300])

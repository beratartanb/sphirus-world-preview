# m_r24g_mcp.py (MCP, in-memory; --vars first): round 24 side fingertip touch. d2024t_touchside: the touching hand stayed ~19 cm (knuckles)
# off the wall: in side mode the finger direction was the forearm projected ON the wall plane (fingers parallel to the wall, tips never
# touch) and the fingertip target offset EN_TO 17 cm. Finger direction now leans into the wall by EN_FIn (side mode only, x (1 - EN_F)):
# Normal(projected - N x EN_FIn x 30 x (1 - EN_F)).
import json, sys, os, re
VARS = '--vars' in sys.argv; HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'ClaudeUnreal_20261105')); import umcp; umcp.init(); umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
NL = chr(10); BQ = chr(96); PA = '/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player'; BP = PA + '.BP_HybridA_Player'
if VARS:
    have = json.dumps(T('BlueprintToolsets.BlueprintToolset.ListVariables', {'blueprint': {'refPath': BP}}))
    if '"EN_FIn"' not in have:
        T('BlueprintToolsets.BlueprintToolset.AddVariable', {'blueprint': {'refPath': BP}, 'name': 'EN_FIn', 'typeName': 'float'})
        T('BlueprintToolsets.BlueprintToolset.SetVariableInstanceEditable', {'blueprint': {'refPath': BP}, 'variableName': 'EN_FIn', 'bInstanceEditable': True})
    print('VARS', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:120]); sys.exit()
K = lambda f: BQ + 'KismetMathLibrary.' + f + BQ; S = lambda v: '(%sself.%s%s)' % (BQ, v, BQ)
rv = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': ''})['content']['returnValue']; d = rv['dsl']; L = d.split(NL)
if 'self.EN_FIn' + BQ in d: print('R24G already'); sys.exit()
edits = []
for s in ('R', 'L'):
    pre = '(set %s/Game/Sphirus/Player/GASP/ABP_Sph_Body_GASP.Palm%s%s ' % (BQ, s, BQ)
    m = [x for x in L if x.strip().startswith(pre)]; assert len(m) == 1; o = m[0]
    a = '(%s %s (* (%s ' % (BQ + 'KismetMathLibrary.MakeRotFromXY' + BQ, '', K('Normal'))
    key = '(' + BQ + 'KismetMathLibrary.MakeRotFromXY' + BQ + ' (* (' + K('Normal') + ' '
    i = o.index(key) + len(key) - 1                      # position of '(' of the Normal argument? we need the Normal's own arg
    p0 = o.index('(' + K('Normal') + ' ', o.index(key)) + len('(' + K('Normal') + ' ')
    dep = 0
    for k in range(p0, len(o)):
        dep += {'(': 1, ')': -1}.get(o[k], 0)
        if dep == 0: break
    arg = o[p0:k + 1]
    N = '(%s %s)' % (K('Vector_Normal2D'), S('EN_N' + s))
    new_arg = '(- %s (* %s (* %s (* 30.0 (- 1.0 %s)))))' % (arg, N, S('EN_FIn'), S('EN_F'))
    n = o[:p0] + new_arg + o[k + 1:]; assert d.count(o) == 1; edits.append({'oldString': o, 'newString': n})
r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rv['revision'], 'scope': '', 'edits': edits})
print('EDIT', 'ok' if not (isinstance(r2, dict) and r2.get('isError')) else str(r2)[:1500])
print('R24G', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:300])

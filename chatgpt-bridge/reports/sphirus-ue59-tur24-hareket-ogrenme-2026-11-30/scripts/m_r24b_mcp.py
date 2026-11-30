# m_r24b_mcp.py (MCP, in-memory; --vars first): round 24 crouch hands. d2024f_crouch hip-in = hands on / inside the visible thigh during
# the crouch walk (t 0.8 along the thigh) and at stand-up (both hands ~4 cm inside the upper thigh). The crouch hand target (round 22,
# LedgeTL/TR when neither ledge nor wall touch owns the hand) shifts each hand INWARD by CR_In and is never checked against the thighs.
# Target E -> E + push, push = horizontal direction from the visible thigh segment (thigh .. calf) x max(0, CR_R - distance).
import json, sys, os
VARS = '--vars' in sys.argv; HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'ClaudeUnreal_20261105')); import umcp; umcp.init(); umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
NL = chr(10); BQ = chr(96); PA = '/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player'; BP = PA + '.BP_HybridA_Player'
if VARS:
    have = json.dumps(T('BlueprintToolsets.BlueprintToolset.ListVariables', {'blueprint': {'refPath': BP}}))
    if '"CR_R"' not in have:
        T('BlueprintToolsets.BlueprintToolset.AddVariable', {'blueprint': {'refPath': BP}, 'name': 'CR_R', 'typeName': 'float'})
        T('BlueprintToolsets.BlueprintToolset.SetVariableInstanceEditable', {'blueprint': {'refPath': BP}, 'variableName': 'CR_R', 'bInstanceEditable': True})
    print('VARS', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:120]); sys.exit()
K = lambda f: BQ + 'KismetMathLibrary.' + f + BQ; S = lambda v: '(%sself.%s%s)' % (BQ, v, BQ)
SOCK = lambda c, b: '(%sSceneComponent.GetSocketLocation%s %s "%s")' % (BQ, BQ, S(c), b)
rv = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': ''})['content']['returnValue']; d = rv['dsl']; L = d.split(NL)
if 'self.CR_R' + BQ in d: print('R24B already'); sys.exit()
edits = []
for s in ('L', 'R'):
    pre = '(set %s/Game/Sphirus/Player/GASP/ABP_Sph_Body_GASP.LedgeT%s%s ' % (BQ, s, BQ)
    m = [x for x in L if x.strip().startswith(pre)]; assert len(m) == 1; o = m[0]
    key = '(%s %s ' % (K('SelectVector'), S('EN_T' + s)); p0 = o.index(key) + len(key); assert o[p0] == '('
    dep = 0
    for k in range(p0, len(o)):
        dep += {'(': 1, ')': -1}.get(o[k], 0)
        if dep == 0: break
    E = o[p0:k + 1]; hs = s.lower()
    C = '(%s %s %s %s)' % (K('FindClosestPointOnSegment'), E, SOCK('Manny', 'thigh_' + hs), SOCK('Manny', 'calf_' + hs))
    V = '(- %s %s)' % (E, C)
    push = '(* (%s %s) (%s 0.0 (- %s (%s %s))))' % (K('Vector_Normal2D'), V, K('FMax'), S('CR_R'), K('VSize'), V)
    n = o[:p0] + '(+ %s %s)' % (E, push) + o[k + 1:]; assert d.count(o) == 1
    edits.append({'oldString': o, 'newString': n})
r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rv['revision'], 'scope': '', 'edits': edits})
print('EDIT', 'ok' if not (isinstance(r2, dict) and r2.get('isError')) else str(r2)[:1500])
print('R24B', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:300])

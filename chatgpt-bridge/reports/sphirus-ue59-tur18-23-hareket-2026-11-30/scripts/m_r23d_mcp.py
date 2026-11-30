# m_r23d_mcp.py (MCP, in-memory; --vars first, then the edit): round 23 hip-in, different approach. hipwhy23 on d2023w walk7 / hop: every
# hip-in frame is the FOREARM (wrist-forearm midpoint) or the hand beside the waist (pelvis block, lateral 10-13 cm, up +4..9 cm), not the
# hand on the thigh - a hand-position guard cannot move the elbow. The existing arm clearance layer (CA_CL -> CA_L -> abduction PS_DAL +
# external twist CA_TW + forearm CA_FF) only measured the palm against the thigh / hip line. A third clearance term is added: forearm
# midpoint against the visible torso axis (Manny pelvis .. spine_03) minus WC_Rad, so a forearm closing on the waist abducts the arm
# through the same smoothed servo. WC_On 0 restores the old clearance exactly.
import json, sys, os
VARS = '--vars' in sys.argv; HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'ClaudeUnreal_20261105')); import umcp; umcp.init(); umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
NL = chr(10); BQ = chr(96); PA = '/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player'; BP = PA + '.BP_HybridA_Player'
if VARS:
    have = json.dumps(T('BlueprintToolsets.BlueprintToolset.ListVariables', {'blueprint': {'refPath': BP}}))
    for n in ('WC_On', 'WC_Rad'):
        if '"%s"' % n not in have:
            T('BlueprintToolsets.BlueprintToolset.AddVariable', {'blueprint': {'refPath': BP}, 'name': n, 'typeName': 'float'})
            T('BlueprintToolsets.BlueprintToolset.SetVariableInstanceEditable', {'blueprint': {'refPath': BP}, 'variableName': n, 'bInstanceEditable': True})
    print('VARS', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:120]); sys.exit()
def K(f): return BQ + 'KismetMathLibrary.' + f + BQ
def S(v): return '(' + BQ + 'self.' + v + BQ + ')'
def SET(v, e): return '(set %sself.%s%s %s)' % (BQ, v, BQ, e)
def SOCK(c, b): return '(%sSceneComponent.GetSocketLocation%s %s "%s")' % (BQ, BQ, S(c), b)
rv = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': ''})['content']['returnValue']; d = rv['dsl']; L = d.split(NL)
if 'self.WC_Rad' + BQ in d: print('R23D already'); sys.exit()
for s in ('L', 'R'):
    rv = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': ''})['content']['returnValue']; d = rv['dsl']; L = d.split(NL)
    m = [i for i, x in enumerate(L) if x.strip().startswith(SET('CA_C' + s, '')[:-2])]; assert len(m) == 1, (s, m); i = m[0]
    b = L[i][:len(L[i]) - len(L[i].lstrip())]; hs = s.lower()
    M = '(* (+ %s %s) 0.5)' % (SOCK('Manny', 'lowerarm_' + hs), SOCK('Manny', 'hand_' + hs))
    term = '(+ (- (%s (- %s (%s %s %s %s))) %s) (* (- 1.0 %s) 100.0))' % (K('VSize'), M, K('FindClosestPointOnSegment'), M, SOCK('Manny', 'pelvis'), SOCK('Manny', 'spine_03'), S('WC_Rad'), S('WC_On'))
    new = b + SET('CA_C' + s, '(%s %s %s)' % (K('FMin'), S('CA_C' + s), term))
    o = L[i] + NL + L[i + 1]; assert d.count(o) == 1
    r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rv['revision'], 'scope': '', 'edits': [{'oldString': o, 'newString': L[i] + NL + new + NL + L[i + 1]}]})
    print('EDIT', s, 'ok' if not (isinstance(r2, dict) and r2.get('isError')) else str(r2)[:2500])
print('R23D', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:400])

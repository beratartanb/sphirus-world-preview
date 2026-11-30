# m_r25a_mcp.py (MCP, in-memory; --vars first): run-up climb d2024q_runwall3: in the approach flight BEFORE the wall step the jump clip
# swings the legs forward and the left foot went 43-47 cm into the wall. The mesh wall guard WG_D was active only while LG / MC / WR_T.
# Now also while falling with the traversal wall close (GT_Dist < WG_FallD).
import json, sys, os
VARS = '--vars' in sys.argv; HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'ClaudeUnreal_20261105')); import umcp; umcp.init(); umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
NL = chr(10); BQ = chr(96); PA = '/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player'; BP = PA + '.BP_HybridA_Player'
if VARS:
    have = json.dumps(T('BlueprintToolsets.BlueprintToolset.ListVariables', {'blueprint': {'refPath': BP}}))
    if '"WG_FallD"' not in have:
        T('BlueprintToolsets.BlueprintToolset.AddVariable', {'blueprint': {'refPath': BP}, 'name': 'WG_FallD', 'typeName': 'float'})
        T('BlueprintToolsets.BlueprintToolset.SetVariableInstanceEditable', {'blueprint': {'refPath': BP}, 'variableName': 'WG_FallD', 'bInstanceEditable': True})
    print('VARS', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:120]); sys.exit()
S = lambda v: '(%sself.%s%s)' % (BQ, v, BQ)
rv = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': ''})['content']['returnValue']; d = rv['dsl']; L = d.split(NL)
if 'self.WG_FallD' + BQ in d: print('R25A already'); sys.exit()
m = [x for x in L if x.strip().startswith('(set %sself.WG_D%s ' % (BQ, BQ))]; assert len(m) == 1; o = m[0]
old = '(or (or (> %s 0.5) (> %s 0.5)) (> %s 0.0))' % (S('LG_State'), S('MC_St'), S('WR_T')); assert o.count(old) == 1, o.count(old)
new = '(or %s (and (%sNavMovementComponent.IsFalling%s %s) (< %s %s)))' % (old, BQ, BQ, S('CharacterMovement'), S('GT_Dist'), S('WG_FallD'))
assert d.count(o) == 1
r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rv['revision'], 'scope': '', 'edits': [{'oldString': o, 'newString': o.replace(old, new)}]})
print('EDIT', 'ok' if not (isinstance(r2, dict) and r2.get('isError')) else str(r2)[:1500])
print('R25A', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:300])

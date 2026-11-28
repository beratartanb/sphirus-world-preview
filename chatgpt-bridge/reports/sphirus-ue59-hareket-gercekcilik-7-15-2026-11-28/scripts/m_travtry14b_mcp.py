# m_travtry14b_mcp.py (MCP, in-memory; after m_travtry14): the jump buffer swallowed a walk-speed press 4.9 m from the wall (armed, never
# reached the window in 0.7 s -> neither jump nor climb). Arm only if the wall enters the window within TR_PendT at the current speed:
# GT_Dist < min(TR_Look, window + speed x TR_PendT); the pending timer gets TR_PendT + 0.2 s.
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'ClaudeUnreal_20261105')); import umcp; umcp.init()
umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
NL = chr(10); BQ = chr(96); PA = '/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player'; BP = PA + '.BP_HybridA_Player'
def K(f): return BQ + 'KismetMathLibrary.' + f + BQ
def S(v): return '(' + BQ + 'self.' + v + BQ + ')'
r = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': ''}); rv = r['content']['returnValue']; L = rv['dsl'].split(NL)
SP = '(%s (%sself.GetVelocity%s))' % (K('VSizeXY'), BQ, BQ)
WIN = '(%s %s 0.0 %s %s %s)' % (K('MapRangeClamped'), S('TR_SpPk'), S('TR_SpB'), S('TR_DA'), S('TR_DB'))
o1 = '(< %s %s)))' % (S('GT_Dist'), S('TR_Look'))
a = [i for i, x in enumerate(L) if x.strip().startswith('(if (and (and (and (<= ' + S('TR_Pend')) and x.rstrip().endswith(o1)]; assert len(a) == 1, a
x = L[a[0]]; n1 = '(< %s (%s %s (+ %s (* %s %s))))))' % (S('GT_Dist'), K('FMin'), S('TR_Look'), WIN, SP, S('TR_PendT'))
o2 = '(set ' + BQ + 'self.TR_Pend' + BQ + ' ' + S('TR_PendT') + '))'; y = L[a[0] + 1]; assert y.strip() == o2, y
edits = [{'oldString': x + NL + y, 'newString': x[:len(x) - len(o1)] + n1 + NL + y.replace(o2, '(set ' + BQ + 'self.TR_Pend' + BQ + ' (+ ' + S('TR_PendT') + ' 0.2)))')}]
r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rv['revision'], 'scope': '', 'edits': edits})
print('TRAVTRYB', 'ok' if not (isinstance(r2, dict) and r2.get('isError')) else str(r2)[:3000], str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:300])

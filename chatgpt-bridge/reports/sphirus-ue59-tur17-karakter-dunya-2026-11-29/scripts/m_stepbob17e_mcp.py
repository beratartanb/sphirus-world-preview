# m_stepbob17e_mcp.py (MCP, in-memory, debug): SB_D1 = owner speed, SB_D2 = speed fade-in, SB_D3 = enclosure lerp (after SB_Z).
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'ClaudeUnreal_20261105')); import umcp; umcp.init()
umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
NL = chr(10); BQ = chr(96); PA = '/Game/Sphirus/Player/Camera/AC_Sph_Camera'; BP = PA + '.AC_Sph_Camera'
rv = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': ''})['content']['returnValue']; L = rv['dsl'].split(NL)
a = [x for x in L if x.startswith('    (set ' + BQ + 'self.SB_Z' + BQ)]; assert len(a) == 1; a = a[0]
SP = '(%sKismetMathLibrary.VSizeXY%s (%sActor.GetVelocity%s (%sself.GetOwner%s)))' % (BQ, BQ, BQ, BQ, BQ, BQ)
K = lambda f: BQ + 'KismetMathLibrary.' + f + BQ; S = lambda v: '(' + BQ + 'self.' + v + BQ + ')'
blk = ['    (set %sself.SB_D1%s %s)' % (BQ, BQ, SP), '    (set %sself.SB_D2%s (%s %s 80.0 180.0 0.0 1.0))' % (BQ, BQ, K('MapRangeClamped'), SP),
       '    (set %sself.SB_D3%s (%s %s %s %s))' % (BQ, BQ, K('Lerp'), S('SB_In'), S('SB_Out'), S('Open'))]
r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rv['revision'], 'scope': '', 'edits': [{'oldString': a, 'newString': a + NL + NL.join(blk)}]})
print('EDIT', 'ok' if not (isinstance(r2, dict) and r2.get('isError')) else str(r2)[:1200])
print(str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:200])
print('SBZ LINE', a[:3000])

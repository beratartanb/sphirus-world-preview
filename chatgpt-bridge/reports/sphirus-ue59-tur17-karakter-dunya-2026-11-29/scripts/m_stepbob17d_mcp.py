# m_stepbob17d_mcp.py (MCP, in-memory): the step-bob lines referenced the event-top binds _returnvalue_6 / _ascharacter, which read 0 in
# the inserted lines (SB_D2 speed gate = 0). Use the owner velocity inline; remove the SB_D1..3 debug lines.
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'ClaudeUnreal_20261105')); import umcp; umcp.init()
umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
NL = chr(10); BQ = chr(96); PA = '/Game/Sphirus/Player/Camera/AC_Sph_Camera'; BP = PA + '.AC_Sph_Camera'
rv = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': ''})['content']['returnValue']; L = rv['dsl'].split(NL)
VEL = '(%sActor.GetVelocity%s (%sself.GetOwner%s))' % (BQ, BQ, BQ, BQ)
SP = '(%sKismetMathLibrary.VSizeXY%s %s)' % (BQ, BQ, VEL)
a = [x for x in L if x.startswith('    (set ' + BQ + 'self.SB_Z' + BQ)]; assert len(a) == 1; a = a[0]
dbg = [x for x in L if x.startswith('    (set ' + BQ + 'self.SB_D')]
new = a.replace('_returnvalue_6', SP).replace('(' + BQ + 'Actor.GetVelocity' + BQ + ' _ascharacter)', VEL)
print('dbg lines', len(dbg), 'refs left', new.count('_returnvalue_6'), new.count('_ascharacter'))
old = NL.join([a] + dbg)
assert rv['dsl'].count(old) == 1
r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rv['revision'], 'scope': '', 'edits': [{'oldString': old, 'newString': new}]})
print('EDIT', 'ok' if not (isinstance(r2, dict) and r2.get('isError')) else str(r2)[:1200])
print(str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:200])
d = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': ''})['content']['returnValue']['dsl']
print('VERIFY', d.count('self.SB_D'), [x[:200] for x in d.split(NL) if 'self.SB_Z' + BQ + ' (' in x])

# m_r24f_mcp.py (MCP, in-memory): d2024m_runwall2 - after a jump that landed short, the contact bump made the capsule briefly fall
# and the wall step fired without any jump (+52 cm kick, no catch). Wall steps now also require a real jump in progress
# (Character JumpCurrentCount > 0).
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', 'ClaudeUnreal_20261105')); import umcp; umcp.init(); umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
NL = chr(10); BQ = chr(96); PA = '/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player'; BP = PA + '.BP_HybridA_Player'
rv = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': ''})['content']['returnValue']; d = rv['dsl']; L = d.split(NL)
key = '(>= (%sself.TR_SpPk%s) (%sself.WR_VMin%s))' % (BQ, BQ, BQ, BQ)
m = [x for x in L if x.strip().startswith('(if ') and key in x]; assert len(m) == 1, len(m); o = m[0]
if 'JumpCurrentCount' in o: print('R24F already'); sys.exit()
for form in ('(%sself.JumpCurrentCount%s)' % (BQ, BQ), '(%sCharacter.JumpCurrentCount%s self)' % (BQ, BQ)):
    n = o.replace(key, '(and %s (> %s 0))' % (key, form), 1)
    r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rv['revision'], 'scope': '', 'edits': [{'oldString': o, 'newString': n}]})
    ok = not (isinstance(r2, dict) and r2.get('isError')); print('EDIT', form, 'ok' if ok else str(r2)[:600])
    if ok: break
print('R24F', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:300])

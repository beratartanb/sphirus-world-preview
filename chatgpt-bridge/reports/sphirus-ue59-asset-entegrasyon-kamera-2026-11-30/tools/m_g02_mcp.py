# m_g02_mcp.py (MCP, in-memory): fix m_g01 - SW_On is the swim FEATURE flag (1 on land), so PS_LocoK stayed 1. Guard = real swimming
# (NavMovementComponent.IsSwimming) instead of SW_On > 0.5.
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'ClaudeUnreal_20261105')); import umcp; umcp.init(); umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
NL = chr(10); BQ = chr(96); PA = '/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player'; BP = PA + '.BP_HybridA_Player'
rv = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': ''})['content']['returnValue']; d = rv['dsl']; L = d.split(NL)
m = [x for x in L if x.strip().startswith('(set %sself.PS_LocoK%s' % (BQ, BQ))]; assert len(m) == 1, len(m); o = m[0]
old = '(> (%sself.SW_On%s) 0.5)' % (BQ, BQ)
if old not in o: print('G02 nothing to do', o[-200:]); sys.exit()
n = o.replace(old, '(%sNavMovementComponent.IsSwimming%s (%sself.CharacterMovement%s))' % (BQ, BQ, BQ, BQ))
r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rv['revision'], 'scope': '', 'edits': [{'oldString': o, 'newString': n}]})
print('EDIT', 'ok' if not (isinstance(r2, dict) and r2.get('isError')) else str(r2)[:800])
print('G02', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:200])

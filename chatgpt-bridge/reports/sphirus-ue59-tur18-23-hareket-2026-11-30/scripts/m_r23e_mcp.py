# m_r23e_mcp.py (MCP, in-memory): the left/right abduction trim ATY_L/R (round 14, sprint left arm abd 28.5 -> 22) ramped in over 30..150
# cm/s, i.e. fully on at WALK: the left arm was trimmed 6 deg toward the waist in every walk - all remaining walk hip-in frames were left
# side (d2023v). Ramp moved to the sprint band 420..560 cm/s (ATY_LK 0 test: walk hip-in 6.3 -> 4.7 %).
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', 'ClaudeUnreal_20261105')); import umcp; umcp.init(); umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
NL = chr(10); BQ = chr(96); PA = '/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player'; BP = PA + '.BP_HybridA_Player'
for s in ('L', 'R'):
    rv = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': ''})['content']['returnValue']; d = rv['dsl']
    old = '30.0 150.0 0.0 1.0)) (%sself.ATY_%sK%s)' % (BQ, s, BQ)
    if d.count(old) != 1: print('R23E', s, 'count', d.count(old)); continue
    L = [x for x in d.split(NL) if old in x]; o = L[0]
    r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rv['revision'], 'scope': '', 'edits': [{'oldString': o, 'newString': o.replace(old, '420.0 560.0 0.0 1.0)) (%sself.ATY_%sK%s)' % (BQ, s, BQ))}]})
    print('EDIT', s, 'ok' if not (isinstance(r2, dict) and r2.get('isError')) else str(r2)[:1500])
print('R23E', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:300])

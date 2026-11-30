# m_r23k_mcp.py (MCP, in-memory; after m_r23j): the swing weight (driver foot speed) removed the benefit - the variable-dt run error is
# in the planted phase as well (d2023tv: x1.8 as without compensation, FT_P bookkeeping verified by hk_ft23). Full capsule-velocity
# compensation (m_r23f) fixed the run (x1.0) but slid planted WALK feet (p50 7 -> 15). Weight now = capsule speed 250..350 cm/s -> 0..1:
# full compensation in jog / sprint, none at walk.
import sys, os, re
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', 'ClaudeUnreal_20261105')); import umcp; umcp.init(); umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
NL = chr(10); BQ = chr(96); PA = '/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player'; BP = PA + '.BP_HybridA_Player'
S = lambda v: '(%sself.%s%s)' % (BQ, v, BQ); K = lambda f: BQ + 'KismetMathLibrary.' + f + BQ
VEL = '(%sself.GetVelocity%s)' % (BQ, BQ)
for s in ('R', 'L'):
    rv = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': ''})['content']['returnValue']; d = rv['dsl']; L = d.split(NL)
    pre = '(set %s/Game/Sphirus/Player/GASP/ABP_Sph_Body_GASP.FootT%s%s ' % (BQ, s, BQ)
    m = [x for x in L if x.strip().startswith(pre)]; assert len(m) == 1; o = m[0]
    w = re.findall(r'\(`KismetMathLibrary\.MapRangeClamped` \(/ \(`KismetMathLibrary\.VSize` \(- _returnvalue_\d+ \(`self\.FT_P%s`\)\)\) \(`KismetMathLibrary\.FMax` \(`self\.FT_PDt`\) 0\.004\)\) 40\.0 120\.0 0\.0 1\.0\)' % s, o)
    if len(w) != 1: print('R23K', s, 'weight not found', len(w)); continue
    n = o.replace(w[0], '(%s (%s %s) 250.0 350.0 0.0 1.0)' % (K('MapRangeClamped'), K('VSizeXY'), VEL)); assert d.count(o) == 1
    r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rv['revision'], 'scope': '', 'edits': [{'oldString': o, 'newString': n}]})
    print('EDIT', s, 'ok' if not (isinstance(r2, dict) and r2.get('isError')) else str(r2)[:1500])
print('R23K', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:300])

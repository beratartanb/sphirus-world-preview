# m_r23j_mcp.py (MCP, in-memory; after m_r23f + m_r23h --vars): final foot compensation on the round-22 foot line (no stride warp):
# capsule velocity x dt x FT_VK x swing weight (driver foot world speed 40..120 cm/s -> 0..1) + FT_PL/FT_PR/FT_PDt bookkeeping.
# Same result as m_r23f -> m_r23h -> m_r23i, which assumed the dropped m_r23 stride-warp line form.
import sys, os, re
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', 'ClaudeUnreal_20261105')); import umcp; umcp.init(); umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
NL = chr(10); BQ = chr(96); PA = '/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player'; BP = PA + '.BP_HybridA_Player'
S = lambda v: '(%sself.%s%s)' % (BQ, v, BQ); K = lambda f: BQ + 'KismetMathLibrary.' + f + BQ
VEL = '(%sself.GetVelocity%s)' % (BQ, BQ); DT = '(%s %s 0.004 0.05)' % (K('FClamp'), S('GR_PDt'))
old_term = '(* %s (* %s %s))' % (VEL, DT, S('FT_VK'))
for s in ('R', 'L'):
    rv = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': ''})['content']['returnValue']; d = rv['dsl']; L = d.split(NL)
    if s == 'R' and 'self.FT_PDt' + BQ in d: print('R23J already'); sys.exit()
    pre = '(set %s/Game/Sphirus/Player/GASP/ABP_Sph_Body_GASP.FootT%s%s ' % (BQ, s, BQ)
    m = [i for i, x in enumerate(L) if x.strip().startswith(pre)]; assert len(m) == 1; i = m[0]; o = L[i]
    assert o.count(old_term) == 1, 'no r23f term'
    rvn = re.findall(r'\(\+ \(\+ (_returnvalue_\d+) \(\+ ', o); assert len(set(rvn)) == 1, rvn; rvn = rvn[0]
    w = '(%s (/ (%s (- %s %s)) (%s %s 0.004)) 40.0 120.0 0.0 1.0)' % (K('MapRangeClamped'), K('VSize'), rvn, S('FT_P' + s), K('FMax'), S('FT_PDt'))
    ib = o[:len(o) - len(o.lstrip())]
    n = o.replace(old_term, '(* %s (* %s (* %s %s)))' % (VEL, DT, S('FT_VK'), w)) + NL + ib + '(set %sself.FT_P%s%s %s)' % (BQ, s, BQ, rvn)
    if s == 'L': n += NL + ib + '(set %sself.FT_PDt%s %s)' % (BQ, BQ, DT)
    oo, nn = o, n
    if d.count(oo) != 1: oo = L[i - 1] + NL + o; nn = L[i - 1] + NL + n
    assert d.count(oo) == 1
    r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rv['revision'], 'scope': '', 'edits': [{'oldString': oo, 'newString': nn}]})
    print('EDIT', s, rvn, 'ok' if not (isinstance(r2, dict) and r2.get('isError')) else str(r2)[:1500])
print('R23J', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:300])

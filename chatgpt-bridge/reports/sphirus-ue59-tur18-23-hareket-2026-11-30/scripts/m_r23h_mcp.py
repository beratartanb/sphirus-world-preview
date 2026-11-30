# m_r23h_mcp.py (MCP, in-memory; --vars first): replaces m_r23f's capsule-velocity term (FT_VK 1: run feet clean but walk stance slide
# p50 7 -> 15 cm/s, because a planted foot was pushed too) with the foot's OWN displacement: target + (driver foot now - driver foot last
# tick) x dt / dt_last x FT_VK. A planted foot has ~0 displacement (no slide); the swing foot gets the frame-timing correction.
import json, sys, os, re
VARS = '--vars' in sys.argv; HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'ClaudeUnreal_20261105')); import umcp; umcp.init(); umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
NL = chr(10); BQ = chr(96); PA = '/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player'; BP = PA + '.BP_HybridA_Player'
if VARS:
    have = json.dumps(T('BlueprintToolsets.BlueprintToolset.ListVariables', {'blueprint': {'refPath': BP}}))
    for n, ty in (('FT_PL', 'Vector'), ('FT_PR', 'Vector'), ('FT_PDt', 'float')):
        if '"%s"' % n not in have:
            T('BlueprintToolsets.BlueprintToolset.AddVariable', {'blueprint': {'refPath': BP}, 'name': n, 'typeName': ty})
    print('VARS', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:120]); sys.exit()
S = lambda v: '(%sself.%s%s)' % (BQ, v, BQ)
VEL = '(%sself.GetVelocity%s)' % (BQ, BQ); DT = '(%sKismetMathLibrary.FClamp%s %s 0.004 0.05)' % (BQ, BQ, S('GR_PDt'))
old_term = '(* %s (* %s %s))' % (VEL, DT, S('FT_VK'))
for s in ('R', 'L'):
    rv = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': ''})['content']['returnValue']; d = rv['dsl']; L = d.split(NL)
    if s == 'R' and 'self.FT_PDt' + BQ in d: print('R23H already'); sys.exit()
    pre = '(set %s/Game/Sphirus/Player/GASP/ABP_Sph_Body_GASP.FootT%s%s ' % (BQ, s, BQ)
    m = [i for i, x in enumerate(L) if x.strip().startswith(pre)]; assert len(m) == 1; i = m[0]; o = L[i]
    assert o.count(old_term) == 1, 'no r23f term'
    rvn = re.findall(r'\(- (_returnvalue_\d+) \(\* \(`self\.GetActorForwardVector` self\)', o); assert len(set(rvn)) == 1, rvn; rvn = rvn[0]
    ratio = '(%sKismetMathLibrary.FClamp%s (/ %s (%sKismetMathLibrary.FMax%s %s 0.004)) 0.5 2.0)' % (BQ, BQ, DT, BQ, BQ, S('FT_PDt'))
    new_term = '(* (- %s %s) (* %s %s))' % (rvn, S('FT_P' + s), S('FT_VK'), ratio)
    ib = o[:len(o) - len(o.lstrip())]
    n = o.replace(old_term, new_term) + NL + ib + '(set %sself.FT_P%s%s %s)' % (BQ, s, BQ, rvn)
    if s == 'L': n += NL + ib + '(set %sself.FT_PDt%s %s)' % (BQ, BQ, DT)
    oo, nn = o, n
    if d.count(oo) != 1: oo = L[i - 1] + NL + o; nn = L[i - 1] + NL + n
    assert d.count(oo) == 1
    r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rv['revision'], 'scope': '', 'edits': [{'oldString': oo, 'newString': nn}]})
    print('EDIT', s, rvn, 'ok' if not (isinstance(r2, dict) and r2.get('isError')) else str(r2)[:1500])
print('R23H', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:300])

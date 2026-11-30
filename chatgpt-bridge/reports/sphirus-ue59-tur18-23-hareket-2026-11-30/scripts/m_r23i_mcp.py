# m_r23i_mcp.py (MCP, in-memory): foot compensation v3. m_r23h (foot's own displacement) changed nothing (variable-dt run feet still
# 1.6-2.0x driver) -> the frame-timing error follows the CAPSULE move; m_r23f (capsule velocity x dt) fixed the run (1.0x) but slid planted
# walk feet (p50 7 -> 15 cm/s). v3: capsule velocity x dt x FT_VK, weighted by swing = MapRange(driver foot world speed 40..120 cm/s -> 0..1),
# so a planted foot is never moved.
import sys, os, re
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', 'ClaudeUnreal_20261105')); import umcp; umcp.init(); umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
NL = chr(10); BQ = chr(96); PA = '/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player'; BP = PA + '.BP_HybridA_Player'
S = lambda v: '(%sself.%s%s)' % (BQ, v, BQ); K = lambda f: BQ + 'KismetMathLibrary.' + f + BQ
VEL = '(%sself.GetVelocity%s)' % (BQ, BQ); DT = '(%s %s 0.004 0.05)' % (K('FClamp'), S('GR_PDt'))
ratio = '(%s (/ %s (%s %s 0.004)) 0.5 2.0)' % (K('FClamp'), DT, K('FMax'), S('FT_PDt'))
for s in ('R', 'L'):
    rv = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': ''})['content']['returnValue']; d = rv['dsl']; L = d.split(NL)
    pre = '(set %s/Game/Sphirus/Player/GASP/ABP_Sph_Body_GASP.FootT%s%s ' % (BQ, s, BQ)
    m = [x for x in L if x.strip().startswith(pre)]; assert len(m) == 1; o = m[0]
    rvn = re.findall(r'\(- (_returnvalue_\d+) \(\* \(`self\.GetActorForwardVector` self\)', o); assert len(set(rvn)) == 1, rvn; rvn = rvn[0]
    old_term = '(* (- %s %s) (* %s %s))' % (rvn, S('FT_P' + s), S('FT_VK'), ratio)
    if o.count(old_term) != 1: print('R23I', s, 'term not found'); continue
    w = '(%s (/ (%s (- %s %s)) (%s %s 0.004)) 40.0 120.0 0.0 1.0)' % (K('MapRangeClamped'), K('VSize'), rvn, S('FT_P' + s), K('FMax'), S('FT_PDt'))
    new_term = '(* %s (* %s (* %s %s)))' % (VEL, DT, S('FT_VK'), w)
    assert d.count(o) == 1
    r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rv['revision'], 'scope': '', 'edits': [{'oldString': o, 'newString': o.replace(old_term, new_term)}]})
    print('EDIT', s, 'ok' if not (isinstance(r2, dict) and r2.get('isError')) else str(r2)[:1500])
print('R23I', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:300])

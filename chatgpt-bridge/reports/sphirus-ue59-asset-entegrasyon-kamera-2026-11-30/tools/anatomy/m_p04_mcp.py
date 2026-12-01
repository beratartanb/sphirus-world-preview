# m_p04_mcp.py (2026-12-01): BP_HybridA_Player - traversal hand target without the one-frame lag.
# Measured (t0_geo_fence / hurdle, AC_Sph_Traversal vaults at 400 cm/s): the visible hands are pinned to the driver hand position of the PREVIOUS
# evaluation (the pawn ticks before the anim update), so a hand that travels with the body trails by v x dt (mean 17-18 cm, max 60); planted hands
# are right (world-static). Target = previous driver hand + its own last displacement (TZ_XL / TZ_XR): 0 extra for planted hands, one frame of
# travel for moving hands. --vars first, then run.
import sys
sys.path.insert(0, r'C:\Users\berat\Documents\Unreal Projects\sphirus_UE59\Tools\ClaudeUnreal_20261105'); import umcp; umcp.init(); umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
PA = '/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player'; BP = PA + '.BP_HybridA_Player'; BQ = chr(96); ABP = '/Game/Sphirus/Player/GASP/ABP_Sph_Body_GASP.'
def q(s): return s.replace("'", BQ)
def P(*a): print(*a, flush=True)
if '--vars' in sys.argv:
    for n in ('TZ_HL', 'TZ_HR', 'TZ_XL', 'TZ_XR'): P(n, str(T('BlueprintToolsets.BlueprintToolset.AddVariable', {'blueprint': {'refPath': BP}, 'name': n, 'typeName': 'Vector'}))[:70])
    P('COMPILE', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:200]); sys.exit(0)
S = 'EventGraph/GR_Foot'
def H(s): return "('SceneComponent.GetSocketLocation' ('self.Mesh') \"hand_%s\")" % s
def edit(find, fn, mark):
    r = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': S}); rv = r['content']['returnValue']; d = rv['dsl']
    lines = [l for l in d.split('\n') if find in l]; assert len(lines) == 1, (find, len(lines)); old = lines[0]
    if mark in (d if mark == 'self.TZ_HL' + BQ + ' (' else old): P('P04', find[-22:], 'already'); return
    r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rv['revision'], 'scope': S, 'edits': [{'oldString': old, 'newString': fn(old)}]})
    P('P04', find[-22:], 'ok' if not (isinstance(r2, dict) and r2.get('isError')) else str(r2)[:1200])
def block(old):
    ind = old[:len(old) - len(old.lstrip())]; out = []
    for X, s in (('L', 'l'), ('R', 'r')):
        out += ["(set 'self.TZ_X%s' ('KismetMathLibrary.SelectVector' (- (* %s 2.0) ('self.TZ_H%s')) %s (< ('KismetMathLibrary.VSize' (- %s ('self.TZ_H%s'))) 60.0)))" % (X, H(s), X, H(s), H(s), X),
                "(set 'self.TZ_H%s' %s)" % (X, H(s))]
    return '\n'.join(ind + q(x) for x in out) + '\n' + old
def use(X, s):
    def f(l):
        o = q("('KismetMathLibrary.SelectVector' %s " % H(s)); assert l.count(o) == 1, l.count(o)
        return l.replace(o, q("('KismetMathLibrary.SelectVector' ('self.TZ_X%s') " % X))
    return f
edit(q("(set '%sLedgeTL' " % ABP), block, 'self.TZ_HL' + BQ + ' (')
edit(q("(set '%sLedgeTL' " % ABP), use('L', 'l'), 'self.TZ_XL')
edit(q("(set '%sLedgeTR' " % ABP), use('R', 'r'), 'self.TZ_XR')
P('P04 COMPILE', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:300])

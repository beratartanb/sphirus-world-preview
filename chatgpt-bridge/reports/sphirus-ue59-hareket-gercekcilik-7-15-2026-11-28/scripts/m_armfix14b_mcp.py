# m_armfix14b_mcp.py (MCP, in-memory; after m_armfix14): the per-side abduction trim (ATY_L / ATY_R) is weighted by moving speed
# (30..150 cm/s -> 0..1, on the ground) instead of the run-only AS_W: the left arm is more open (walk p50 12.6 vs 8.9 deg) and wanders
# laterally (walk lateral range L 7-9 vs R 4-5 cm) at walking speed too.
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'ClaudeUnreal_20261105')); import umcp; umcp.init()
umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
NL = chr(10); BQ = chr(96); PA = '/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player'; BP = PA + '.BP_HybridA_Player'
def K(f): return BQ + 'KismetMathLibrary.' + f + BQ
def S(v): return '(' + BQ + 'self.' + v + BQ + ')'
r = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': ''}); rv = r['content']['returnValue']; L = rv['dsl'].split(NL)
SP = '(%s (%sself.GetVelocity%s))' % (K('VSizeXY'), BQ, BQ)
GND = '(%sNavMovementComponent.IsMovingOnGround%s (%sself.CharacterMovement%s))' % (BQ, BQ, BQ, BQ)
W = '(* (%s 1.0 0.0 %s) (%s %s 30.0 150.0 0.0 1.0))' % (K('SelectFloat'), GND, K('MapRangeClamped'), SP)
edits = []
for v, kk in (('ATY_L', 'ATY_LK'), ('ATY_R', 'ATY_RK')):
    a = [i for i, x in enumerate(L) if x.strip() == '(set %sself.%s%s (* %s %s))' % (BQ, v, BQ, S('AS_W'), S(kk))]; assert len(a) == 1, (v, a)
    x = L[a[0]]; edits.append({'oldString': x, 'newString': x.replace('(* %s %s)' % (S('AS_W'), S(kk)), '(* %s %s)' % (W, S(kk)))})
r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rv['revision'], 'scope': '', 'edits': edits})
print('ARMFIX14B', 'ok' if not (isinstance(r2, dict) and r2.get('isError')) else str(r2)[:2000], str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:200])

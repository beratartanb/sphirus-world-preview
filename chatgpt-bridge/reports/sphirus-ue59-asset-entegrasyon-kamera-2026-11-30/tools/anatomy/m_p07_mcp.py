# m_p07_mcp.py (2026-12-01, visual pass): BP_HybridA_Player - the traversal hand pin is per hand and only where it is a contact.
# Measured (a_self.py on v4_ladder / v4_wall / v4_ledge): in the entry / run-up phases of a traversal clip the hands hang beside the thighs; pinning them
# to the DRIVER hand positions (narrower hips, shorter thighs) puts the visible hands 4-9 cm INSIDE the visible thighs for 8-19 % of the frames.
# Pin weight per hand TZ_PL / TZ_PR = max(planted: hand speed 15..60 cm/s -> 1..0, raised: hand 5 below .. 20 above the pelvis -> 0..1), interpolated;
# LedgeAL / LedgeAR and PalmAL / PalmAR use TZ_W x TZ_P*. Hanging / free hands near the hips stay on the FK retarget (as in locomotion). --vars first.
import sys
sys.path.insert(0, r'C:\Users\berat\Documents\Unreal Projects\sphirus_UE59\Tools\ClaudeUnreal_20261105'); import umcp; umcp.init(); umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
PA = '/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player'; BP = PA + '.BP_HybridA_Player'; BQ = chr(96); DQ = chr(34); NL = chr(10)
def q(s): return s.replace("'", BQ)
def P(*a): print(*a, flush=True)
if '--vars' in sys.argv:
    for n in ('TZ_PL', 'TZ_PR'): P(n, str(T('BlueprintToolsets.BlueprintToolset.AddVariable', {'blueprint': {'refPath': BP}, 'name': n, 'typeName': 'float'}))[:70])
    P('COMPILE', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:200]); sys.exit(0)
def rd(S):
    r = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': S}); rv = r['content']['returnValue']; return rv['dsl'], rv['revision']
def wr(S, rev, old, new, tag):
    r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rev, 'scope': S, 'edits': [{'oldString': old, 'newString': new}]})
    P('P07', tag, 'ok' if not (isinstance(r2, dict) and r2.get('isError')) else str(r2)[:1200])
dt = "('KismetMathLibrary.FClamp' ('self.GR_PDt') 0.004 0.05)"
def sock(b): return "('SceneComponent.GetSocketLocation' ('self.Mesh') " + DQ + b + DQ + ")"
# 1. per-hand pin weight, before the hand samples are updated (the line that sets TZ_Spd was added by m_p06)
S = 'EventGraph/GR_Foot'; d, rev = rd(S)
if 'self.TZ_PL' + BQ + ' (' in d: P('P07 weights already')
else:
    lines = [l for l in d.split(NL) if q("(set 'self.TZ_Spd' ") in l]; assert len(lines) == 1; old = lines[0]; ind = old[:len(old) - len(old.lstrip())]; add = []
    for X, s in (('L', 'l'), ('R', 'r')):
        sp = "(/ ('KismetMathLibrary.VSize' (- %s ('self.TZ_H%s'))) %s)" % (sock('hand_' + s), X, dt)
        up = "(- (.z %s) (.z %s))" % (sock('hand_' + s), sock('pelvis'))
        add.append("(set 'self.TZ_P%s' ('KismetMathLibrary.FInterpTo' ('self.TZ_P%s') ('KismetMathLibrary.FMax' ('KismetMathLibrary.MapRangeClamped' %s 15.0 60.0 1.0 0.0) ('KismetMathLibrary.MapRangeClamped' %s -5.0 20.0 0.0 1.0)) %s 10.0))" % (X, X, sp, up, dt))
    wr(S, rev, old, NL.join(ind + q(a) for a in add) + NL + old, 'weights')
# 2. hand IK alpha
for X in ('L', 'R'):
    d, rev = rd(S); a = q("('KismetMathLibrary.FMax' ('self.TZ_W') ('self.LH_A%s'))" % X)
    lines = [l for l in d.split(NL) if a in l]
    if not lines: P('P07 LedgeA' + X, 'already' if q("(* ('self.TZ_W') ('self.TZ_P%s'))" % X) in d else 'NOT FOUND'); continue
    assert len(lines) == 1; old = lines[0]
    wr(S, rev, old, old.replace(a, q("('KismetMathLibrary.FMax' (* ('self.TZ_W') ('self.TZ_P%s')) ('self.LH_A%s'))" % (X, X))), 'LedgeA' + X)
# 3. palm rotation alpha
S = 'EventGraph/GR_Contact'
for X in ('L', 'R'):
    d, rev = rd(S); a = q("('KismetMathLibrary.FMax' ('self.TZ_W') ('KismetMathLibrary.SelectFloat' ('self.ES_A%s')" % X)
    lines = [l for l in d.split(NL) if a in l]
    if not lines: P('P07 PalmA' + X, 'already' if q("(* ('self.TZ_W') ('self.TZ_P%s'))" % X) in d else 'NOT FOUND'); continue
    assert len(lines) == 1; old = lines[0]
    wr(S, rev, old, old.replace(a, q("('KismetMathLibrary.FMax' (* ('self.TZ_W') ('self.TZ_P%s')) ('KismetMathLibrary.SelectFloat' ('self.ES_A%s')" % (X, X))), 'PalmA' + X)
P('P07 COMPILE', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:300])

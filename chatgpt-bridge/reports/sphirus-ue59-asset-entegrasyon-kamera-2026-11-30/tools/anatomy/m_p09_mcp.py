# m_p09_mcp.py (2026-12-01): BP_HybridA_Player GR_Foot - traversal hand / thigh clearance + toe distance.
# Measured (a_self.py w8_*): in the first frames of START clips the hands still hang at the hips; the visible hips are wider and the thigh thicker than
# the driver's, so the hand sits 5-9 cm inside the visible thigh (driver 0-3). A LOW hand (below pelvis + 15) whose pin target is closer than 11 cm to
# the visible thigh axis is pushed straight out of it (max 12 cm) and its pin weight TZ_PL / TZ_PR is raised so the IK applies the push.
# Toe: wall contact keeps the ball 5.5 cm (was 8) off the surface.
import sys
sys.path.insert(0, r'C:\Users\berat\Documents\Unreal Projects\sphirus_UE59\Tools\ClaudeUnreal_20261105'); import umcp; umcp.init(); umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
PA = '/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player'; BP = PA + '.BP_HybridA_Player'; BQ = chr(96); DQ = chr(34); NL = chr(10)
def q(s): return s.replace("'", BQ)
def P(*a): print(*a, flush=True)
def one(d, key):
    l = [x for x in d.split(NL) if q(key) in x]; assert len(l) == 1, (key, len(l)); return l[0]
dt = "('KismetMathLibrary.FClamp' ('self.GR_PDt') 0.004 0.05)"
def sD(b): return "('SceneComponent.GetSocketLocation' ('self.Mesh') " + DQ + b + DQ + ")"
def sV(b): return "('SceneComponent.GetSocketLocation' ('self.Manny') " + DQ + b + DQ + ")"
S = 'EventGraph/GR_Foot'; r = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': S}); d = r['content']['returnValue']['dsl']; rev = r['content']['returnValue']['revision']; E = []
if 'FindClosestPointOnSegment' + BQ + ' (' + BQ + 'self.TZ_XL' in d: P('P09 already'); sys.exit(0)
for X, s in (('L', 'l'), ('R', 'r')):
    hip = sV('thigh_' + s); knee = sV('calf_' + s); hd = sD('hand_' + s)
    low = "('KismetMathLibrary.MapRangeClamped' (- (.z %s) (.z %s)) 0.0 15.0 1.0 0.0)" % (hd, sD('pelvis'))
    def cp(p): return "('KismetMathLibrary.FindClosestPointOnSegment' %s %s %s)" % (p, hip, knee)
    near = "(* %s ('KismetMathLibrary.MapRangeClamped' ('KismetMathLibrary.VSize' (- %s %s)) 11.0 15.0 1.0 0.0))" % (low, hd, cp(hd))
    o = one(d, "(set 'self.TZ_P%s' " % X); ind = o[:len(o) - len(o.lstrip())]
    sp = "(/ ('KismetMathLibrary.VSize' (- %s ('self.TZ_H%s'))) %s)" % (hd, X, dt); up = "(- (.z %s) (.z %s))" % (hd, sD('pelvis'))
    E.append((o, ind + q("(set 'self.TZ_P%s' ('KismetMathLibrary.FInterpTo' ('self.TZ_P%s') ('KismetMathLibrary.FMax' ('KismetMathLibrary.FMax' ('KismetMathLibrary.MapRangeClamped' %s 15.0 60.0 1.0 0.0) ('KismetMathLibrary.MapRangeClamped' %s -5.0 20.0 0.0 1.0)) %s) %s 10.0))" % (X, X, sp, up, near, dt))))
    o = one(d, "(set 'self.TZ_X%s' " % X); xl = "('self.TZ_X%s')" % X
    E.append((o, o + NL + ind + q("(set 'self.TZ_X%s' (+ %s (* ('KismetMathLibrary.Normal' (- %s %s)) (* %s ('KismetMathLibrary.FClamp' (- 11.0 ('KismetMathLibrary.VSize' (- %s %s))) 0.0 12.0)))))" % (X, xl, xl, cp(xl), low, xl, cp(xl)))))
    o = one(d, "(set 'self.TZ_FW%s' " % X); k = '8.0) 0.0 24.0)'; assert o.count(k) == 1; E.append((o, o.replace(k, '5.5) 0.0 24.0)')))
r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rev, 'scope': S, 'edits': [{'oldString': a, 'newString': b} for a, b in E]})
P('P09', 'ok' if not (isinstance(r2, dict) and r2.get('isError')) else str(r2)[:1800])
P('P09 COMPILE', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:300])

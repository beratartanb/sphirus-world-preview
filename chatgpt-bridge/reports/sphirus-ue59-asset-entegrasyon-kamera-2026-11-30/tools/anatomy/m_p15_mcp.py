# m_p15_mcp.py (2026-12-01): BP_HybridA_Player GR_Foot - the traversal hand pin lets go of FAST hands.
# Measured (a_sweep.py s1): in free moves the pinned hand followed a target that is one pose frame old: visible-to-driver hand p95 / max
# Backflip 39 / 66 cm, Backhandspring 50 / 58, Cartwheel 34 / 77, DiveRoll 24 / 33, DoubleTicTac 32 / 41. A world-space pin is only right for a hand
# that is (nearly) still. TZ_P* = max(planted (15..60 cm/s -> 1..0), max(raised, low) x gate (150..350 cm/s -> 1..0)), interpolation 20 / s.
import sys
sys.path.insert(0, r'C:\Users\berat\Documents\Unreal Projects\sphirus_UE59\Tools\ClaudeUnreal_20261105'); import umcp; umcp.init(); umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
PA = '/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player'; BP = PA + '.BP_HybridA_Player'; BQ = chr(96); DQ = chr(34); NL = chr(10)
def q(s): return s.replace("'", BQ)
def one(d, key):
    l = [x for x in d.split(NL) if q(key) in x]; assert len(l) == 1, (key, len(l)); return l[0]
dt = "('KismetMathLibrary.FClamp' ('self.GR_PDt') 0.004 0.05)"
def sD(b): return "('SceneComponent.GetSocketLocation' ('self.Mesh') " + DQ + b + DQ + ")"
S = 'EventGraph/GR_Foot'; r = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': S}); d = r['content']['returnValue']['dsl']; rev = r['content']['returnValue']['revision']; E = []
for X, s in (('L', 'l'), ('R', 'r')):
    hd = sD('hand_' + s); o = one(d, "(set 'self.TZ_P%s' " % X); ind = o[:len(o) - len(o.lstrip())]
    sp = "(/ ('KismetMathLibrary.VSize' (- (- %s ('self.TZ_H%s')) (- ('self.K2_GetActorLocation') ('self.TZ_Loc')))) %s)" % (hd, X, dt); spw = "(/ ('KismetMathLibrary.VSize' (- %s ('self.TZ_H%s'))) %s)" % (hd, X, dt); up = "(- (.z %s) (.z %s))" % (hd, sD('pelvis'))
    E.append((o, ind + q("(set 'self.TZ_P%s' ('KismetMathLibrary.FInterpTo' ('self.TZ_P%s') ('KismetMathLibrary.FMax' ('KismetMathLibrary.MapRangeClamped' %s 15.0 60.0 1.0 0.0) (* ('KismetMathLibrary.FMax' ('KismetMathLibrary.MapRangeClamped' %s -5.0 20.0 0.0 1.0) ('KismetMathLibrary.MapRangeClamped' %s 0.0 15.0 1.0 0.0)) ('KismetMathLibrary.MapRangeClamped' %s 150.0 350.0 1.0 0.0))) %s 20.0))" % (X, X, spw, up, up, sp, dt))))
r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rev, 'scope': S, 'edits': [{'oldString': a, 'newString': b} for a, b in E]})
print('P15', 'ok' if not (isinstance(r2, dict) and r2.get('isError')) else str(r2)[:1800])
print('P15 COMPILE', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:300])

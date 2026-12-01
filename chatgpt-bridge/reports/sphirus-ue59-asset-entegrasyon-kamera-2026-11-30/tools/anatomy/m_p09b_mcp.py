# m_p09b_mcp.py: the traversal hand pin stays on for LOW hands too (TZ_P* = max(planted, raised, low)). Measured (q_self.py w9_ladder): in the first
# 3 frames of a START clip the unpinned visible hand hangs 12 cm from the driver hand with its fingertips 1-3 cm from the visible thigh axis (the
# locomotion arm trim PS_LocoK drops to 0 at once); the driver hand is 20 cm clear. The m_p09 push keeps a pinned low hand out of the thigh capsule.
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
    sp = "(/ ('KismetMathLibrary.VSize' (- %s ('self.TZ_H%s'))) %s)" % (hd, X, dt); up = "(- (.z %s) (.z %s))" % (hd, sD('pelvis'))
    E.append((o, ind + q("(set 'self.TZ_P%s' ('KismetMathLibrary.FInterpTo' ('self.TZ_P%s') ('KismetMathLibrary.FMax' ('KismetMathLibrary.FMax' ('KismetMathLibrary.MapRangeClamped' %s 15.0 60.0 1.0 0.0) ('KismetMathLibrary.MapRangeClamped' %s -5.0 20.0 0.0 1.0)) ('KismetMathLibrary.MapRangeClamped' %s 0.0 15.0 1.0 0.0)) %s 10.0))" % (X, X, sp, up, up, dt))))
r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rev, 'scope': S, 'edits': [{'oldString': a, 'newString': b} for a, b in E]})
print('P09b', 'ok' if not (isinstance(r2, dict) and r2.get('isError')) else str(r2)[:1800])
print('P09b COMPILE', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:300])

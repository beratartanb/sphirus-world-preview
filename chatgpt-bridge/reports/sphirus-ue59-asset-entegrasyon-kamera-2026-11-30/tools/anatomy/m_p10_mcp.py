# m_p10_mcp.py (2026-12-01): BP_HybridA_Player GR_Foot - traversal hand targets are extrapolated RELATIVE TO THE CAPSULE and the pawn publishes the
# capsule location it sampled at (TZ_Loc). BP_Sph_TravZone (v11, m_z05) ticks after the pawn and adds the capsule motion that happened after the
# sample (entry alignment, join shifts, root motion) to the ABP hand / foot targets. Measured before (q_self2.py w10_ladder): at a zone entry the
# capsule is moved 62 cm in 3 frames AFTER the pawn computed world-space targets: the pinned hand stayed 12 cm behind, 9 cm inside the thigh.
import sys
sys.path.insert(0, r'C:\Users\berat\Documents\Unreal Projects\sphirus_UE59\Tools\ClaudeUnreal_20261105'); import umcp; umcp.init(); umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
PA = '/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player'; BP = PA + '.BP_HybridA_Player'; BQ = chr(96); DQ = chr(34); NL = chr(10)
def q(s): return s.replace("'", BQ)
def one(d, key):
    l = [x for x in d.split(NL) if q(key) in x]; assert len(l) >= 1, key; return l[0]
if '--vars' in sys.argv:
    print(str(T('BlueprintToolsets.BlueprintToolset.AddVariable', {'blueprint': {'refPath': BP}, 'name': 'TZ_Loc', 'typeName': 'Vector'}))[:80])
    print(str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:200]); sys.exit(0)
def sD(b): return "('SceneComponent.GetSocketLocation' ('self.Mesh') " + DQ + b + DQ + ")"
S = 'EventGraph/GR_Foot'; r = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': S}); d = r['content']['returnValue']['dsl']; rev = r['content']['returnValue']['revision']; E = []
assert 'self.TZ_Loc' not in d, 'already'
cm = "(- ('self.K2_GetActorLocation') ('self.TZ_Loc'))"
for X, s in (('L', 'l'), ('R', 'r')):
    hd = sD('hand_' + s); o = one(d, "(set 'self.TZ_X%s' (+ ('KismetMathLibrary.MakeVector' 0.0 0.0 ('self.TZ_HZ%s'))" % (X, X)); ind = o[:len(o) - len(o.lstrip())]
    E.append((o, ind + q("(set 'self.TZ_X%s' (+ ('KismetMathLibrary.MakeVector' 0.0 0.0 ('self.TZ_HZ%s')) ('KismetMathLibrary.SelectVector' (- (- (* %s 2.0) ('self.TZ_H%s')) %s) %s (< ('KismetMathLibrary.VSize' (- (- %s ('self.TZ_H%s')) %s)) 60.0))))" % (X, X, hd, X, cm, hd, hd, X, cm))))
o = one(d, "(set 'self.TZ_HR' "); ind = o[:len(o) - len(o.lstrip())]
E.append((o, o + NL + ind + q("(set 'self.TZ_Loc' ('self.K2_GetActorLocation'))")))
r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rev, 'scope': S, 'edits': [{'oldString': a, 'newString': b} for a, b in E]})
print('P10', 'ok' if not (isinstance(r2, dict) and r2.get('isError')) else str(r2)[:1800])
print('P10 COMPILE', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:300])

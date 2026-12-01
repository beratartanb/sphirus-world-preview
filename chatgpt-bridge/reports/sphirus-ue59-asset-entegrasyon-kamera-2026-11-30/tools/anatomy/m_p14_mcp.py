# m_p14_mcp.py (2026-12-01): BP_HybridA_Player GR_Foot - the traversal leg layer moves to the foot-frame solver of m_abp09 (KneeA* / KneeF* / KneeO*).
# The world-space traversal foot pin of m_p08 / m_p11 is neutralised (FootA* no longer raised by TZ_W; the extrapolation and wall push terms of
# FootT* are x 0): a world target from the pawn is one pose frame late. KneeA* = TZ_W; KneeF* = toe-to-wall push in the foot's bone space.
import sys
sys.path.insert(0, r'C:\Users\berat\Documents\Unreal Projects\sphirus_UE59\Tools\ClaudeUnreal_20261105'); import umcp; umcp.init(); umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
PA = '/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player'; BP = PA + '.BP_HybridA_Player'; BQ = chr(96); DQ = chr(34); NL = chr(10); ABP = '/Game/Sphirus/Player/GASP/ABP_Sph_Body_GASP.'
def q(s): return s.replace("'", BQ)
def one(d, key):
    l = [x for x in d.split(NL) if q(key) in x]; assert len(l) == 1, (key, len(l)); return l[0]
S = 'EventGraph/GR_Foot'; r = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': S}); d = r['content']['returnValue']['dsl']; rev = r['content']['returnValue']['revision']; E = []
assert 'KneeAL' not in d, 'already'
for X, s in (('R', 'r'), ('L', 'l')):
    o = one(d, "(set '%sFootA%s' " % (ABP, X)); a = q("(set '%sFootA%s' ('KismetMathLibrary.FMax' ('self.TZ_W') " % (ABP, X)); assert o.count(a) == 1
    E.append((o, o.replace(a, q("(set '%sFootA%s' ('KismetMathLibrary.FMax' 0.0 " % (ABP, X)))))
    o = one(d, "(set '%sFootT%s' " % (ABP, X)); a1 = q("0.0 40.0) ('self.TZ_W'))"); a2 = q("(* ('self.GetActorForwardVector') ('self.TZ_FW%s'))" % X); assert o.count(a1) == 1 and o.count(a2) == 1, (o.count(a1), o.count(a2))
    E.append((o, o.replace(a1, '0.0 40.0) 0.0)').replace(a2, q("(* ('self.GetActorForwardVector') 0.0)"))))
    o = one(d, "(set '%sKneeO%s' " % (ABP, X)); ind = o[:len(o) - len(o.lstrip())]
    add = ["(set '%sKneeF%s' ('KismetMathLibrary.LessLess_VectorRotator' (* ('self.GetActorForwardVector') ('self.TZ_FW%s')) ('SceneComponent.GetSocketRotation' ('self.Mesh') %sfoot_%s%s)) _asabp_sph_body_gasp)" % (ABP, X, X, DQ, s, DQ),
           "(set '%sKneeA%s' ('self.TZ_W') _asabp_sph_body_gasp)" % (ABP, X)]
    E.append((o, o + NL + NL.join(ind + q(x) for x in add)))
r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rev, 'scope': S, 'edits': [{'oldString': x, 'newString': y} for x, y in E]})
print('P14', 'ok' if not (isinstance(r2, dict) and r2.get('isError')) else str(r2)[:1800])
print('P14 COMPILE', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:300])

# m_p13_mcp.py (2026-12-01): fix of m_p11 - FT_PR / FT_PL are already updated earlier in GR_Foot (foot delta read 0, the pinned foot stayed one pose
# frame behind: error = -(driver foot move), up to 43 cm on the pole). The extrapolation uses the ball delta against TZ_FPR / TZ_FPL (set later).
import sys
sys.path.insert(0, r'C:\Users\berat\Documents\Unreal Projects\sphirus_UE59\Tools\ClaudeUnreal_20261105'); import umcp; umcp.init(); umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
PA = '/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player'; BP = PA + '.BP_HybridA_Player'; BQ = chr(96); DQ = chr(34); NL = chr(10); ABP = '/Game/Sphirus/Player/GASP/ABP_Sph_Body_GASP.'
def q(s): return s.replace("'", BQ)
def one(d, key):
    l = [x for x in d.split(NL) if q(key) in x]; assert len(l) == 1, (key, len(l)); return l[0]
S = 'EventGraph/GR_Foot'; r = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': S}); d = r['content']['returnValue']['dsl']; rev = r['content']['returnValue']['revision']; E = []
for X, rv, s in (('R', '_returnvalue_3', 'r'), ('L', '_returnvalue_5', 'l')):
    o = one(d, "(set '%sFootT%s' " % (ABP, X)); a = q("(- %s ('self.FT_P%s'))" % (rv, X)); assert o.count(a) == 1, o.count(a)
    E.append((o, o.replace(a, q("(- ('SceneComponent.GetSocketLocation' ('self.Mesh') %sball_%s%s) ('self.TZ_FP%s'))" % (DQ, s, DQ, X)))))
r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rev, 'scope': S, 'edits': [{'oldString': x, 'newString': y} for x, y in E]})
print('P13', 'ok' if not (isinstance(r2, dict) and r2.get('isError')) else str(r2)[:1800])
print('P13 COMPILE', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:300])

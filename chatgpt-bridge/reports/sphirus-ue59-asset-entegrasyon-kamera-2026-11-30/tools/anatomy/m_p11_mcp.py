# m_p11_mcp.py (2026-12-01): BP_HybridA_Player GR_Foot - the traversal foot pin gets the same one-frame, capsule-relative extrapolation as the hands.
# Measured (a_pin.py w11_*): with FootA* = TZ_W the pinned visible foot followed the driver foot one pose frame late: p95 6.5-8.4 cm, max 21-32 cm
# on moving feet (before the pin: p95 1.7). FootT* += clamp(foot - previous foot - capsule motion, 40 cm) x TZ_W.
import sys
sys.path.insert(0, r'C:\Users\berat\Documents\Unreal Projects\sphirus_UE59\Tools\ClaudeUnreal_20261105'); import umcp; umcp.init(); umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
PA = '/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player'; BP = PA + '.BP_HybridA_Player'; BQ = chr(96); NL = chr(10); ABP = '/Game/Sphirus/Player/GASP/ABP_Sph_Body_GASP.'
def q(s): return s.replace("'", BQ)
def one(d, key):
    l = [x for x in d.split(NL) if q(key) in x]; assert len(l) == 1, (key, len(l)); return l[0]
S = 'EventGraph/GR_Foot'; r = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': S}); d = r['content']['returnValue']['dsl']; rev = r['content']['returnValue']['revision']; E = []
tail = ' _asabp_sph_body_gasp)'
for X, rv in (('R', '_returnvalue_3'), ('L', '_returnvalue_5')):
    assert q("(set 'self.FT_P%s' %s)" % (X, rv)) in d, X
    o = one(d, "(set '%sFootT%s' " % (ABP, X)); head = q("(set '%sFootT%s' " % (ABP, X)); assert o.rstrip().endswith(tail) and 'ClampVectorSize' not in o
    ex = "(* ('KismetMathLibrary.ClampVectorSize' (- (- %s ('self.FT_P%s')) (- ('self.K2_GetActorLocation') ('self.TZ_Loc'))) 0.0 40.0) ('self.TZ_W'))" % (rv, X)
    E.append((o, o.rstrip()[:-len(tail)].replace(head, head + q("(+ %s " % ex)) + ')' + tail))
r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rev, 'scope': S, 'edits': [{'oldString': a, 'newString': b} for a, b in E]})
print('P11', 'ok' if not (isinstance(r2, dict) and r2.get('isError')) else str(r2)[:1800])
print('P11 COMPILE', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:300])

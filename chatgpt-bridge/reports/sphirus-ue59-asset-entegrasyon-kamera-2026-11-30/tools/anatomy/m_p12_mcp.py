# m_p12_mcp.py (2026-12-01): BP_HybridA_Player GR_Foot - the locomotion velocity lead of the foot IK target (GetVelocity x dt x FT_VK) is off during
# traversal (x (1 - TZ_W)): there the capsule motion after the sample is added exactly by the zone (m_z05 v11), so the lead counted it twice
# (a_pin.py w12: foot p95 8-12 cm, max 26-43 cm on moving feet).
import sys
sys.path.insert(0, r'C:\Users\berat\Documents\Unreal Projects\sphirus_UE59\Tools\ClaudeUnreal_20261105'); import umcp; umcp.init(); umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
PA = '/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player'; BP = PA + '.BP_HybridA_Player'; BQ = chr(96); NL = chr(10); ABP = '/Game/Sphirus/Player/GASP/ABP_Sph_Body_GASP.'
def q(s): return s.replace("'", BQ)
def one(d, key):
    l = [x for x in d.split(NL) if q(key) in x]; assert len(l) == 1, (key, len(l)); return l[0]
S = 'EventGraph/GR_Foot'; r = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': S}); d = r['content']['returnValue']['dsl']; rev = r['content']['returnValue']['revision']; E = []
a = q("(* ('self.GetVelocity') (* ('KismetMathLibrary.FClamp' ('self.GR_PDt') 0.004 0.05) (* ('self.FT_VK')"); b = q("(* ('self.GetVelocity') (* (* (- 1.0 ('self.TZ_W')) ('KismetMathLibrary.FClamp' ('self.GR_PDt') 0.004 0.05)) (* ('self.FT_VK')")
for X in ('R', 'L'):
    o = one(d, "(set '%sFootT%s' " % (ABP, X)); assert o.count(a) == 1, o.count(a); E.append((o, o.replace(a, b)))
r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rev, 'scope': S, 'edits': [{'oldString': x, 'newString': y} for x, y in E]})
print('P12', 'ok' if not (isinstance(r2, dict) and r2.get('isError')) else str(r2)[:1800])
print('P12 COMPILE', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:300])

# m_p16_mcp.py (2026-12-01): BP_HybridA_Player - the visible body's landing / stop LEAN LIMITER (ABP PL_Spine3 / PL_Spine5, cap LeanCorrMax) is off
# while a traversal zone montage plays: LeanCorrMax = 40 x PS_FW x (1 - TZ_W).
# Measured (sweep d3_Cartwheel): the limiter sat at its cap (-20 / -20 deg, component space) through cartwheels, flips, rolls, handsprings and cat
# vaults - any clip whose trunk is far from upright: visible spine_05 21 cm, head 34 cm, shoulders 31 cm, hand 60 cm from the driver's.
import sys
sys.path.insert(0, r'C:\Users\berat\Documents\Unreal Projects\sphirus_UE59\Tools\ClaudeUnreal_20261105'); import umcp; umcp.init(); umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
PA = '/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player'; BP = PA + '.BP_HybridA_Player'; BQ = chr(96); NL = chr(10)
def q(s): return s.replace("'", BQ)
for S in ('EventGraph/GR_Posture', 'EventGraph/GR_Contact', 'EventGraph/GR_Foot'):
    r = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': S}); d = r['content']['returnValue']['dsl']; rev = r['content']['returnValue']['revision']
    l = [x for x in d.split(NL) if q("ABP_Sph_Body_GASP.LeanCorrMax' ") in x]
    if not l: continue
    assert len(l) == 1; o = l[0]; a = q("(* 40.0 ('self.PS_FW'))"); assert o.count(a) == 1, o[:300]
    r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rev, 'scope': S, 'edits': [{'oldString': o, 'newString': o.replace(a, q("(* (* 40.0 ('self.PS_FW')) (- 1.0 ('self.TZ_W')))"))}]})
    print('P16', S, 'ok' if not (isinstance(r2, dict) and r2.get('isError')) else str(r2)[:1500]); break
else: print('P16 LeanCorrMax line NOT FOUND')
print('P16 COMPILE', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:300])

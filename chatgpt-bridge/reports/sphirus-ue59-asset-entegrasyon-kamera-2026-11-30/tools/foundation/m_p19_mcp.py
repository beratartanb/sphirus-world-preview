# m_p19_mcp.py (2026-12-01): BP_HybridA_Player - finger shape of a zone clip comes from the CONTACT PLAN, per hand.
# Before: grip weight = "the hand is slow" (speed 15..60 cm/s), open-hand weight one expression for both hands and 0 in zones. Review finding
# (Crawl): hands on the ground stayed fists (the clip's own retargeted fingers).
#   TZ_GripW / TZ_GripWR = interp to TZ_Grip x TZ_W x driver curve CtAL / CtAR   (hold contact of that hand, plan weight)
#   ABP HandOpenW / HandOpenWR = max(old expression, TZ_W x driver curve CtOL / CtOR)   (CtO* = the hand rests flat on a low surface: plan 'low' evidence)
# Curves are read by the pawn (one frame late: fingers only, no position depends on them).
import sys
sys.path.insert(0, r'C:\Users\berat\Documents\Unreal Projects\sphirus_UE59\Tools\ClaudeUnreal_20261105'); import umcp; umcp.init(); umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
PA = '/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player'; BP = PA + '.BP_HybridA_Player'; BQ = chr(96); DQ = chr(34); NL = chr(10)
ABP = '/Game/Sphirus/Player/GASP/ABP_Sph_Body_GASP'
def q(s): return s.replace("'", BQ)
def ok(r): return 'ok' if not (isinstance(r, dict) and r.get('isError')) else str(r)[:1500]
def cv(n): return "('AnimInstance.GetCurveValue' ('SkeletalMeshComponent.GetAnimInstance' ('self.Mesh')) " + DQ + n + DQ + ")"
S = 'EventGraph/GR_Foot'; r = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': S}); d = r['content']['returnValue']['dsl']; rev = r['content']['returnValue']['revision']; E = []
if 'CtAL' not in d:
    for v, c in (('TZ_GripW', 'CtAL'), ('TZ_GripWR', 'CtAR')):
        l = [x for x in d.split(NL) if x.strip().startswith(q("(set 'self.%s' " % v))]; assert len(l) == 1, (v, len(l)); o = l[0]; ind = o[:len(o) - len(o.lstrip())]
        E.append((o, ind + q("(set 'self.%s' ('KismetMathLibrary.FInterpTo' ('self.%s') (* (* ('self.TZ_Grip') ('self.TZ_W')) %s) ('KismetMathLibrary.FClamp' ('self.GR_PDt') 0.004 0.05) 10.0))" % (v, v, cv(c)))))
    r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rev, 'scope': S, 'edits': [{'oldString': a, 'newString': b} for a, b in E]}); print('P19 GRIP', ok(r2))
S = 'EventGraph/GR_Posture'; r = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': S}); d = r['content']['returnValue']['dsl']; rev = r['content']['returnValue']['revision']; E = []
if 'CtOL' not in d:
    for v, c in (('HandOpenW', 'CtOL'), ('HandOpenWR', 'CtOR')):
        k = q("(set '%s.%s' " % (ABP, v)); l = [x for x in d.split(NL) if k in x]; assert len(l) == 1, (v, len(l)); o = l[0]
        i0 = o.index(k) + len(k); i1 = o.rindex(' _as'); expr = o[i0:i1]
        E.append((o, o[:i0] + q("('KismetMathLibrary.FMax' (* ('self.TZ_W') %s) " % cv(c)) + expr + ')' + o[i1:]))
    r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rev, 'scope': S, 'edits': [{'oldString': a, 'newString': b} for a, b in E]}); print('P19 OPEN', ok(r2))
print('P19 COMPILE', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:200])

# m_p17_mcp.py (2026-12-01): BP_HybridA_Player - contact plan (GR_CtPlan) + RETIRE the pawn-driven traversal contact layer v2.
# GR_CtPlan is called by ABP_Sph_Body_GASP while it updates (the driver mesh has evaluated this frame): it copies the driver clip's contact-plan
# curves (CtPel / CtFL / CtFR / CtHL / CtHR x XYZ, contact_solve.py) into the visible body's AnimBP. No curve = zero = no-op.
# Retired in GR_Foot (they were symptom layers on top of a retarget that pinned every foot to the driver in every frame):
#   world hand pin (TZ_PL / TZ_PR -> 0), knee guard (TZ_KS*, KneeO*), toe-to-wall push (TZ_FW*, KneeF*, KneeA*), rung snap (TZ_HZ*), hand / thigh push.
# Steps: --event (create the event, body), --retire (GR_Foot edits). Compile after each.
import sys
sys.path.insert(0, r'C:\Users\berat\Documents\Unreal Projects\sphirus_UE59\Tools\ClaudeUnreal_20261105'); import umcp; umcp.init(); umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
PA = '/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player'; BP = PA + '.BP_HybridA_Player'; BQ = chr(96); DQ = chr(34); NL = chr(10)
ABP = '/Game/Sphirus/Player/GASP/ABP_Sph_Body_GASP'
def q(s): return s.replace("'", BQ)
def ok(r): return 'ok' if not (isinstance(r, dict) and r.get('isError')) else str(r)[:1800]
if '--event' in sys.argv:
    print('ADD', str(T('BlueprintToolsets.BlueprintToolset.AddEvent', {'blueprint': {'refPath': BP}, 'eventName': 'GR_CtPlan', 'position': {'x': 12000, 'y': 9000}}))[:160])
    S = 'EventGraph/GR_CtPlan'; r = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': S}); d = r['content']['returnValue']['dsl']; rev = r['content']['returnValue']['revision']
    print('READ', repr(d[:200]))
    def cv(n): return "('AnimInstance.GetCurveValue' ('SkeletalMeshComponent.GetAnimInstance' ('self.Mesh')) " + DQ + n + DQ + ")"
    body = ["(event 'GR_CtPlan'", "  (bind _asabp_sph_body_gasp (cast '%s' ('SkeletalMeshComponent.GetAnimInstance' ('self.Manny'))))" % ABP]
    for v in ('CtPel', 'CtFL', 'CtFR', 'CtHL', 'CtHR'):
        body.append("  (set '%s.%s' ('KismetMathLibrary.MakeVector' %s %s %s) _asabp_sph_body_gasp)" % (ABP, v, cv(v + 'X'), cv(v + 'Y'), cv(v + 'Z')))
    body[-1] += ')'
    r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rev, 'scope': S, 'edits': [{'oldString': d.strip(), 'newString': q(NL.join(body))}]})
    print('P17 EVENT', ok(r2))
if '--retire' in sys.argv:
    S = 'EventGraph/GR_Foot'; r = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': S}); d = r['content']['returnValue']['dsl']; rev = r['content']['returnValue']['revision']
    L = d.split(NL); E = []; n = 0
    def starts(x, k): return x.strip().startswith(q(k))
    DROP = ["(set 'self.TZ_FWL'", "(set 'self.TZ_FWR'", "(set 'self.TZ_KSL'", "(set 'self.TZ_KSR'", "(set '%s.KneeOL'" % ABP, "(set '%s.KneeOR'" % ABP, "(set '%s.KneeFL'" % ABP, "(set '%s.KneeFR'" % ABP,
            "(set '%s.KneeAL'" % ABP, "(set '%s.KneeAR'" % ABP, "(set 'self.TZ_HZL'", "(set 'self.TZ_HZR'"]
    for i, x in enumerate(L):
        ind = x[:len(x) - len(x.lstrip())]
        if starts(x, "(set 'self.TZ_PL' ("): E.append((x, ind + q("(set 'self.TZ_PL' 0.0)"))); n += 1
        elif starts(x, "(set 'self.TZ_PR' ("): E.append((x, ind + q("(set 'self.TZ_PR' 0.0)"))); n += 1
        elif any(starts(x, k) for k in DROP): E.append((x + NL, '')); n += 1
        elif starts(x, "(set 'self.TZ_XL' (+ ('self.TZ_XL')") or starts(x, "(set 'self.TZ_XR' (+ ('self.TZ_XR')"): E.append((x + NL, '')); n += 1          # hand / thigh push
        elif x.strip().startswith('(bind (_outhit_') and i + 1 < len(L) and (starts(L[i + 1], "(set 'self.TZ_FW") or starts(L[i + 1], "(set 'self.TZ_KS")): E.append((x + NL, '')); n += 1   # toe / knee traces
    assert n >= 16, n
    r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rev, 'scope': S, 'edits': [{'oldString': a, 'newString': b} for a, b in E]})
    print('P17 RETIRE', n, ok(r2))
print('P17 COMPILE', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:300])

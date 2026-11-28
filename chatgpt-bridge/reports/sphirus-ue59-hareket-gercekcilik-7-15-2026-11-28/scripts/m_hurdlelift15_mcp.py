# m_hurdlelift15_mcp.py (MCP, in-memory): hurdle clearance (2026-11-28 user: jumping over objects the body goes through them). Measured
# (v60, run hurdle over a 40 cm deep box): visible pelvis 7 / 13 cm and legs 17-19 cm inside 100 / 125 cm boxes, feet 6-14 cm at 70 cm.
# While the GASP hurdle runs (TR_Kind 2, flying, not TR_Fail) the visible body (Manny, attached to the driver mesh) is lifted by
# HU_K x (GT_H - HU_H0) inside a window over the obstacle (driver pelvis progress past the front face from -HU_Pre to depth + HU_Post,
# HU_Fade cm ramps), eased 15 /s.
import json, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'ClaudeUnreal_20261105')); import umcp; umcp.init()
umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
NL = chr(10); BQ = chr(96); PA = '/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player'; BP = PA + '.BP_HybridA_Player'
have = json.dumps(T('BlueprintToolsets.BlueprintToolset.ListVariables', {'blueprint': {'refPath': BP}}))
for n, ed in (('HU_Z', 0), ('HU_K', 1), ('HU_H0', 1), ('HU_Pre', 1), ('HU_Post', 1), ('HU_Fade', 1)):
    if '"%s"' % n not in have:
        T('BlueprintToolsets.BlueprintToolset.AddVariable', {'blueprint': {'refPath': BP}, 'name': n, 'typeName': 'float'})
        if ed: T('BlueprintToolsets.BlueprintToolset.SetVariableInstanceEditable', {'blueprint': {'refPath': BP}, 'variableName': n, 'bInstanceEditable': True})
T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False})
r = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': ''}); rv = r['content']['returnValue']; L = rv['dsl'].split(NL)
if any('HU_Z' + BQ in x for x in L): print('HURDLE already'); sys.exit()
def K(f): return BQ + 'KismetMathLibrary.' + f + BQ
def S(v): return '(' + BQ + 'self.' + v + BQ + ')'
def SET(v, e): return '(set ' + BQ + 'self.' + v + BQ + ' ' + e + ')'
N2 = '(%s (.x %s) (.y %s))' % (K('MakeVector'), S('GT_N'), S('GT_N'))
PV = '(%sSceneComponent.GetSocketLocation%s (%sself.Mesh%s) "pelvis")' % (BQ, BQ, BQ, BQ)
SS = '(* -1.0 (%s (- (%s (.x %s) (.y %s)) (%s (.x %s) (.y %s))) %s))' % (K('Dot_VectorVector'), K('MakeVector'), PV, PV, K('MakeVector'), S('GT_P'), S('GT_P'), N2)
DEP = '(%s %s 20.0)' % (K('FMax'), S('GT_D'))
WIN = '(%s (%s (/ (+ %s %s) %s) (/ (- (+ %s %s) %s) %s)))' % (K('FClamp'), K('FMin'), SS, S('HU_Pre'), S('HU_Fade'), DEP, S('HU_Post'), SS, S('HU_Fade'))
ACT = '(and (and (== %s 2.0) (not %s)) (%sNavMovementComponent.IsFlying%s (%sself.CharacterMovement%s)))' % (S('TR_Kind'), S('TR_Fail'), BQ, BQ, BQ, BQ)
TGT = '(%s (* (* %s (%s 0.0 (- %s %s))) %s) 0.0 %s)' % (K('SelectFloat'), S('HU_K'), K('FMax'), S('GT_H'), S('HU_H0'), WIN, ACT)
t = [i for i, x in enumerate(L) if x.strip().startswith('(set ' + BQ + 'self.TR_GndT' + BQ + ' ')]; assert len(t) == 1
x = L[t[0]]; ind = x[:len(x) - len(x.lstrip())]
blk = [ind + SET('HU_Z', '(%s %s %s DeltaSeconds 15.0)' % (K('FInterpTo'), S('HU_Z'), TGT)),
       ind + '(%sSceneComponent.K2_SetRelativeLocation%s (%sself.Manny%s) (%s 0.0 0.0 %s) false false)' % (BQ, BQ, BQ, BQ, K('MakeVector'), S('HU_Z'))]
r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rv['revision'], 'scope': '', 'edits': [{'oldString': x, 'newString': x + NL + NL.join(blk)}]})
print('HURDLE', 'ok' if not (isinstance(r2, dict) and r2.get('isError')) else str(r2)[:3000], str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:300])

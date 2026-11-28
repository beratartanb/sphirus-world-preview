# m_landcap15_mcp.py (MCP, in-memory): trunk pitch cap (2026-11-28 user photo: after a jump the waist bends to ~90 deg on landing).
# Owner: the GASP land clips themselves (M_Relaxed_Jump_F_Land_Run/Sprint_Light: pelvis->neck pitch 75-76 deg at the impact, ~0.8 s).
# LD_E = eased excess of the driver trunk pitch (pelvis -> neck_01 vs vertical, actor forward) over LD_Cap, only on the ground, standing
# (not crouched, no interaction, no ledge / climb state); the visible spine_03 / spine_05 pitch channels (VI_Spine3/5 Z) get
# LD_S x LD_Frac x LD_E split 50/50 (LD_S = sign / gain).
import json, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'ClaudeUnreal_20261105')); import umcp; umcp.init()
umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
NL = chr(10); BQ = chr(96); PA = '/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player'; BP = PA + '.BP_HybridA_Player'
have = json.dumps(T('BlueprintToolsets.BlueprintToolset.ListVariables', {'blueprint': {'refPath': BP}}))
for n, ed in (('LD_E', 0), ('LD_Cap', 1), ('LD_S', 1), ('LD_Frac', 1), ('LD_P', 0)):
    if '"%s"' % n not in have:
        T('BlueprintToolsets.BlueprintToolset.AddVariable', {'blueprint': {'refPath': BP}, 'name': n, 'typeName': 'float'})
        if ed: T('BlueprintToolsets.BlueprintToolset.SetVariableInstanceEditable', {'blueprint': {'refPath': BP}, 'variableName': n, 'bInstanceEditable': True})
T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False})
r = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': ''}); rv = r['content']['returnValue']; L = rv['dsl'].split(NL)
if any('LD_E' + BQ in x for x in L): print('LANDCAP already'); sys.exit()
def K(f): return BQ + 'KismetMathLibrary.' + f + BQ
def S(v): return '(' + BQ + 'self.' + v + BQ + ')'
def SET(v, e): return '(set ' + BQ + 'self.' + v + BQ + ' ' + e + ')'
GND = '(%sNavMovementComponent.IsMovingOnGround%s (%sself.CharacterMovement%s))' % (BQ, BQ, BQ, BQ)
def SK(b): return '(%sSceneComponent.GetSocketLocation%s (%sself.Mesh%s) "%s")' % (BQ, BQ, BQ, BQ, b)
V = '(- %s %s)' % (SK('neck_01'), SK('pelvis'))
PITCH = '(%s (%s %s (%sself.GetActorForwardVector%s self)) (.z %s))' % (K('DegAtan2'), K('Dot_VectorVector'), V, BQ, BQ, V)
GATE = '(and (and %s (not (%sself.bIsCrouched%s))) (and (< %s 0.5) (and (< %s 0.5) (and (< %s 0.5) (< %s 0.5)))))' % (GND, BQ, BQ, S('CT_State'), S('LG_State'), S('MC_St'), S('MS_St'))
edits = []
s3 = [i for i, x in enumerate(L) if x.strip().startswith('(set ' + BQ + '/Game/Sphirus/Player/GASP/ABP_Sph_Body_GASP.VI_Spine3' + BQ)]; assert len(s3) == 1
x = L[s3[0]]; ind = x[:len(x) - len(x.lstrip())]
pre = [ind + SET('LD_P', PITCH),
       ind + SET('LD_E', '(%s %s (%s (%s 0.0 (- %s %s)) 0.0 %s) %s 12.0)' % (K('FInterpTo'), S('LD_E'), K('SelectFloat'), K('FMax'), S('LD_P'), S('LD_Cap'), GATE, S('GR_PDt')))]
ADD = '(%s 0.0 0.0 (* (* %s %s) (* 0.5 %s)))' % (K('MakeVector'), S('LD_S'), S('LD_Frac'), S('LD_E'))
for idx in (s3[0], [i for i, y in enumerate(L) if y.strip().startswith('(set ' + BQ + '/Game/Sphirus/Player/GASP/ABP_Sph_Body_GASP.VI_Spine5' + BQ)][0]):
    y = L[idx]; tail = ' _asabp_sph_body_gasp)'; assert y.rstrip().endswith(tail), y[-60:]
    head = '(set ' + BQ + '/Game/Sphirus/Player/GASP/ABP_Sph_Body_GASP.VI_Spine' + ('3' if idx == s3[0] else '5') + BQ + ' '
    k = y.index(head) + len(head); expr = y[k:y.rstrip().rindex(tail)]
    ny = y[:k] + '(+ ' + expr + ' ' + ADD + ')' + tail
    if idx == s3[0]: ny = NL.join(pre) + NL + ny
    edits.append({'oldString': y, 'newString': ny})
r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rv['revision'], 'scope': '', 'edits': edits})
print('LANDCAP', 'ok' if not (isinstance(r2, dict) and r2.get('isError')) else str(r2)[:3000], str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:200])

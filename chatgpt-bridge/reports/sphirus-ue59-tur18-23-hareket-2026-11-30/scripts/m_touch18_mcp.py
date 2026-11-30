# m_touch18_mcp.py (MCP, in-memory; ONE batched DSL edit): round 18 EnviroSense-style environment touch (user: "Enviro sense ile karakterin
# yakın yerlere dokunmasını dokunacağı yerin uzaklığına göre avuç içi yaslamak veya parmak ucuyla uzaktan dokunmak gibi geliştir").
# The EnviroSense hand-IK layer cannot be inserted into ABP_Sph_Body_GASP (anim-graph writes crash this editor), so the behaviour runs on
# what the body ABP already has: ledge-hand TwoBoneIK (LedgeTL/TR + LedgeAL/AR, world targets), palm ModifyBone (PalmL/R + PalmAL/AR) and
# the EnviroSense hand poses retargeted earlier (MH_U_AS_RelaxedFlatHands = HandOpenW, MH_U_AS_GripHands = HandGripW).
# Per side: sphere trace (r 6) from the shoulder (Manny upperarm, -EN_Z cm) along the side direction turned EN_FwdK forward, length EN_Reach;
# valid = near-vertical surface (|N.z| < 0.6). Distance d: d < EN_Palm -> palm press (wrist EN_PO off the surface, palm turned onto it, open
# flat hand); EN_Palm..EN_Reach -> fingertip touch (wrist EN_TO off the surface, palm alpha EN_TipPalm, slight curl). Gate: on ground, no
# montage, no ledge state, speed fade EN_V0..EN_V1, EN_On. Alpha EN_A x reach fade, smoothed at EN_K /s. Ledge hands keep priority.
import json, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'ClaudeUnreal_20261105')); import umcp; umcp.init()
umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
NL = chr(10); BQ = chr(96); PA = '/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player'; BP = PA + '.BP_HybridA_Player'
VEC = [('EN_TL', 'vector'), ('EN_TR', 'vector'), ('EN_NL', 'vector'), ('EN_NR', 'vector')]
FL = ['EN_AL', 'EN_AR', 'EN_PL', 'EN_PR', 'EN_DL', 'EN_DR']
ED = ['EN_On', 'EN_Reach', 'EN_Palm', 'EN_PO', 'EN_TO', 'EN_Z', 'EN_FwdK', 'EN_V0', 'EN_V1', 'EN_A', 'EN_K', 'EN_TipPalm']
have = json.dumps(T('BlueprintToolsets.BlueprintToolset.ListVariables', {'blueprint': {'refPath': BP}}))
for n, t in VEC + [(x, 'float') for x in FL + ED]:
    if '"%s"' % n not in have:
        T('BlueprintToolsets.BlueprintToolset.AddVariable', {'blueprint': {'refPath': BP}, 'name': n, 'typeName': t})
        if n in ED: T('BlueprintToolsets.BlueprintToolset.SetVariableInstanceEditable', {'blueprint': {'refPath': BP}, 'variableName': n, 'bInstanceEditable': True})
T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False})
def K(f): return BQ + 'KismetMathLibrary.' + f + BQ
def S(v): return '(' + BQ + 'self.' + v + BQ + ')'
def SET(v, e): return '(set ' + BQ + 'self.' + v + BQ + ' ' + e + ')'
def MR(x, a, b, c, d): return '(%s %s %s %s %s %s)' % (K('MapRangeClamped'), x, a, b, c, d)
DT = '(%s %s 0.004 0.05)' % (K('FClamp'), S('GR_PDt'))
GND = '(%sNavMovementComponent.IsMovingOnGround%s (%sself.CharacterMovement%s))' % (BQ, BQ, BQ, BQ)
MONT = '(%sAnimInstance.IsAnyMontagePlaying%s (%sSkeletalMeshComponent.GetAnimInstance%s (%sself.Mesh%s)))' % (BQ, BQ, BQ, BQ, BQ, BQ)
SP = '(%s (%sself.GetVelocity%s))' % (K('VSizeXY'), BQ, BQ)
FWD = '(%sself.GetActorForwardVector%s)' % (BQ, BQ); RGT = '(%sself.GetActorRightVector%s)' % (BQ, BQ)
def SOCK(b): return '(%sSceneComponent.GetSocketLocation%s (%sself.Manny%s) "%s")' % (BQ, BQ, BQ, BQ, b)
def V3(x, y, z): return '(%s %s %s %s)' % (K('MakeVector'), x, y, z)
def SC(v, k): return '(* %s %s)' % (v, V3(k, k, k))
def BRK(h, f): return '(.%s (%sGameplayStatics.BreakHitResult%s %s))' % (f, BQ, BQ, h)
GATE = '(* (* (%s 1.0 0.0 (and (and %s (not %s)) (< %s 0.5))) %s) %s)' % (K('SelectFloat'), GND, MONT, S('LG_State'), MR(SP, S('EN_V0'), S('EN_V1'), '1.0', '0.0'), S('EN_On'))
rv = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': ''})['content']['returnValue']; L = rv['dsl'].split(NL)
if 'self.EN_TL' + BQ + ' (' in rv['dsl']: print('TOUCH18 already'); sys.exit()
anchor = [x for x in L if 'ABP_Sph_Body_GASP.LedgeTL' + BQ + ' (' in x]; assert len(anchor) == 1; anchor = anchor[0]
ind = anchor[:len(anchor) - len(anchor.lstrip())]
blk = []
for s, sg, up in (('L', '-1.0', 'upperarm_l'), ('R', '1.0', 'upperarm_r')):
    st = '(- %s %s)' % (SOCK(up), V3('0.0', '0.0', S('EN_Z')))
    dr = '(%s (+ %s %s))' % (K('Normal'), SC(RGT, sg), SC(FWD, S('EN_FwdK')))
    hv, ok = '_enhit_' + s.lower(), '_enok_' + s.lower()
    blk.append(ind + '(bind (%s %s) (%sKismetSystemLibrary.SphereTraceSingle%s %s (+ %s %s) 6.0 "TraceTypeQuery1"))' % (hv, ok, BQ, BQ, st, st, SC(dr, S('EN_Reach'))))
    valid = '(and %s (< (%s (.z %s)) 0.6))' % (ok, K('Abs'), BRK(hv, 'ImpactNormal'))
    d = '(%s (- %s %s))' % (K('VSize'), BRK(hv, 'ImpactPoint'), st)
    blk.append(ind + SET('EN_D' + s, '(%s %s 999.0 %s)' % (K('SelectFloat'), d, valid)))
    blk.append(ind + SET('EN_N' + s, '(%s %s %s %s)' % (K('SelectVector'), BRK(hv, 'ImpactNormal'), S('EN_N' + s), valid)))
    tip = MR(S('EN_D' + s), S('EN_Palm'), '(+ %s 6.0)' % S('EN_Palm'), '0.0', '1.0')
    off = '(%s %s %s %s)' % (K('Lerp'), S('EN_PO'), S('EN_TO'), tip)
    tgt = '(+ %s %s)' % (BRK(hv, 'ImpactPoint'), SC(S('EN_N' + s), off))
    blk.append(ind + SET('EN_T' + s, '(%s %s (%s %s %s %s 6.0) %s)' % (K('SelectVector'), '(%s %s %s %s 8.0)' % (K('VInterpTo'), S('EN_T' + s), tgt, DT), K('VInterpTo'), S('EN_T' + s), S('EN_T' + s), DT, valid)))
    blk.append(ind + SET('EN_P' + s, '(%s %s %s %s 6.0)' % (K('FInterpTo'), S('EN_P' + s), tip, DT)))
    a = '(* (* %s %s) %s)' % (GATE, S('EN_A'), MR(S('EN_D' + s), S('EN_Reach'), '(- %s 10.0)' % S('EN_Reach'), '0.0', '1.0'))
    blk.append(ind + SET('EN_A' + s, '(%s %s %s %s %s)' % (K('FInterpTo'), S('EN_A' + s), a, DT, S('EN_K'))))
edits = [{'oldString': anchor, 'newString': NL.join(blk) + NL + anchor}]
for s in ('L', 'R'):
    tl = [x for x in L if 'ABP_Sph_Body_GASP.LedgeT' + s + BQ + ' (' + BQ + 'self.LH_T' + s + BQ + ')' in x]; assert len(tl) == 1, ('T', s, len(tl)); tl = tl[0]
    edits.append({'oldString': tl, 'newString': tl.replace('(' + BQ + 'self.LH_T' + s + BQ + ')', '(%s %s %s (> %s 0.02))' % (K('SelectVector'), S('LH_T' + s), S('EN_T' + s), S('LH_A' + s)), 1)})
    al = [x for x in L if 'ABP_Sph_Body_GASP.LedgeA' + s + BQ + ' (' + BQ + 'self.LH_A' + s + BQ + ')' in x]; assert len(al) == 1, ('A', s, len(al)); al = al[0]
    edits.append({'oldString': al, 'newString': al.replace('(' + BQ + 'self.LH_A' + s + BQ + ')', '(%s %s (%s %s 0.0 (> %s 0.02)))' % (K('FMax'), S('LH_A' + s), K('SelectFloat'), S('EN_A' + s), S('LH_A' + s)), 1)})
    # palm: when the touch is stronger than the contact reach, turn the palm onto the touched surface (tangent = actor forward on the plane)
    pr = [x for x in L if 'ABP_Sph_Body_GASP.Palm' + s + BQ + ' (' in x]; assert len(pr) == 1, ('P', s); pr = pr[0]
    a0 = pr.index('ABP_Sph_Body_GASP.Palm' + s + BQ) + len('ABP_Sph_Body_GASP.Palm' + s + BQ) + 1; dd = 0
    for k in range(a0, len(pr)):
        if pr[k] == '(': dd += 1
        elif pr[k] == ')':
            dd -= 1
            if dd == 0: break
    old_e = pr[a0:k + 1]; n2 = '(%s %s)' % (K('Vector_Normal2D'), S('EN_N' + s)); n2 = n2 if s == 'L' else SC(n2, '-1.0')
    tan = '(%s (- %s %s))' % (K('Normal'), FWD, SC('(%s %s)' % (K('Vector_Normal2D'), S('EN_N' + s)), '(%s %s (%s %s))' % (K('Dot_VectorVector'), FWD, K('Vector_Normal2D'), S('EN_N' + s))))
    tan = tan if s == 'L' else SC(tan, '-1.0')
    new_e = '(%s (%s %s %s) %s (> %s %s))' % (K('SelectRotator'), K('MakeRotFromXY'), tan, n2, old_e, S('EN_A' + s), S('CT_ReachA'))
    edits.append({'oldString': pr, 'newString': pr[:a0] + new_e + pr[k + 1:]})
    pa = [x for x in L if 'ABP_Sph_Body_GASP.PalmA' + s + BQ + ' (' in x]; assert len(pa) == 1, ('PA', s); pa = pa[0]
    a0 = pa.index('ABP_Sph_Body_GASP.PalmA' + s + BQ) + len('ABP_Sph_Body_GASP.PalmA' + s + BQ) + 1; dd = 0
    for k in range(a0, len(pa)):
        if pa[k] == '(': dd += 1
        elif pa[k] == ')':
            dd -= 1
            if dd == 0: break
    old_e = pa[a0:k + 1]
    new_e = '(%s %s (* %s (%s 1.0 %s %s)))' % (K('FMax'), old_e, S('EN_A' + s), K('Lerp'), S('EN_TipPalm'), S('EN_P' + s))
    edits.append({'oldString': pa, 'newString': pa[:a0] + new_e + pa[k + 1:]})
# hand pose: palm press = relaxed flat open hand, fingertip = half open + slight curl
ho = [x for x in L if 'ABP_Sph_Body_GASP.HandOpenW' + BQ + ' (' in x]; assert len(ho) == 1; ho = ho[0]
hg = [x for x in L if 'ABP_Sph_Body_GASP.HandGripW' + BQ + ' (' in x]; assert len(hg) == 1; hg = hg[0]
def wrap(line, tag, extra):
    a0 = line.index(tag) + len(tag) + 1; dd = 0
    for k in range(a0, len(line)):
        if line[k] == '(': dd += 1
        elif line[k] == ')':
            dd -= 1
            if dd == 0: break
    return line[:a0] + '(%s %s %s)' % (K('FMax'), line[a0:k + 1], extra) + line[k + 1:]
openw = '(%s (* %s (%s 1.0 0.5 %s)) (* %s (%s 1.0 0.5 %s)))' % (K('FMax'), S('EN_AL'), K('Lerp'), S('EN_PL'), S('EN_AR'), K('Lerp'), S('EN_PR'))
gripw = '(%s (* %s (* 0.25 %s)) (* %s (* 0.25 %s)))' % (K('FMax'), S('EN_AL'), S('EN_PL'), S('EN_AR'), S('EN_PR'))
edits.append({'oldString': ho, 'newString': wrap(ho, 'ABP_Sph_Body_GASP.HandOpenW' + BQ, openw)})
edits.append({'oldString': hg, 'newString': wrap(hg, 'ABP_Sph_Body_GASP.HandGripW' + BQ, gripw)})
for e in edits: assert rv['dsl'].count(e['oldString']) == 1, e['oldString'][:100]
r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rv['revision'], 'scope': '', 'edits': edits})
print('EDIT', len(edits), 'ok' if not (isinstance(r2, dict) and r2.get('isError')) else str(r2)[:1500])
print('TOUCH18', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:300])

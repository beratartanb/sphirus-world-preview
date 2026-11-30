# m_r20b_mcp.py (MCP, in-memory; --vars first, then the edit; --offline dry-runs on Saved/UE59Work/r20/pawn_dsl_b.txt): round 20 follow-up.
#  1 front wall press never engaged (d20e_hitwalk): the contact lock zeroes the consumed move input at the wall -> condition on the raw
#    world input GR_RawIn; the one-hand contact reach (AC_Sph_Motion CtA) and its palm rotation give way while the press is on.
#  2 stand-off by speed: walking she stopped with the capsule centre 72 cm from the wall (arms cannot reach a chest-height press);
#    CT_StandOffW below 150 cm/s .. CT_StandOff above 350.
#  3 climb end: push_up was held to 2.15 clip s; its last 0.3 s is a stand pose with the hands by / behind the hips (user: hands stay
#    together behind her on top) -> HC_End (1.9).
#  4 STOP GLIDE (user: stops should lose speed gradually): releasing the input above GL_V0 keeps a fading input along the velocity for
#    GL_Dur s (scale GL_S0 -> GL_S1), so the capsule first loses speed over a few steps and the stop clip starts from a lower speed
#    (research: adults stop a run over ~5 steps with the trunk extended; a walk stops in < 2 steps).
import json, sys, os
OFF = '--offline' in sys.argv; VARS = '--vars' in sys.argv; HERE = os.path.dirname(os.path.abspath(__file__))
if not OFF:
    sys.path.insert(0, os.path.join(HERE, '..', 'ClaudeUnreal_20261105')); import umcp; umcp.init(); umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
NL = chr(10); BQ = chr(96); PA = '/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player'; BP = PA + '.BP_HybridA_Player'
NEWF = ['HC_End', 'CT_StandOffW', 'GL_On', 'GL_T', 'GL_Dur', 'GL_V0', 'GL_S0', 'GL_S1']; NEWV = ['GL_Dir']
if VARS:
    have = json.dumps(T('BlueprintToolsets.BlueprintToolset.ListVariables', {'blueprint': {'refPath': BP}}))
    for n, ty in [(x, 'float') for x in NEWF] + [(x, 'Vector') for x in NEWV]:
        if '"%s"' % n not in have:
            print(n, str(T('BlueprintToolsets.BlueprintToolset.AddVariable', {'blueprint': {'refPath': BP}, 'name': n, 'typeName': ty}))[:90])
            T('BlueprintToolsets.BlueprintToolset.SetVariableInstanceEditable', {'blueprint': {'refPath': BP}, 'variableName': n, 'bInstanceEditable': True})
    print('VARS', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:120]); sys.exit()
def K(f): return BQ + 'KismetMathLibrary.' + f + BQ
def S(v): return '(' + BQ + 'self.' + v + BQ + ')'
def SET(v, e): return '(set %sself.%s%s %s)' % (BQ, v, BQ, e)
FWD = '(%sself.GetActorForwardVector%s)' % (BQ, BQ); SP = '(%s (%sself.GetVelocity%s))' % (K('VSizeXY'), BQ, BQ)
CM = S('CharacterMovement')
rv = {'dsl': open(os.path.join(HERE, '..', '..', 'Saved', 'UE59Work', 'r20', 'pawn_dsl_b.txt'), encoding='utf8').read(), 'revision': ''} if OFF else T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': ''})['content']['returnValue']
d = rv['dsl']; L = d.split(NL)
if 'self.HC_End' + BQ in d: print('R20B already'); sys.exit()
E = {}
def idx(pred, what, n=1):
    m = [i for i, x in enumerate(L) if pred(x)]; assert len(m) == n, (what, len(m)); return m if n > 1 else m[0]
def rep(i, a, b, cnt=1):
    s = E.get(i, L[i]); assert s.count(a) == cnt, (a[:90], s.count(a)); E[i] = s.replace(a, b)
def ind(i): return L[i][:len(L[i]) - len(L[i].lstrip())]
INP = '(%sself.GetLastMovementInputVector%s)' % (BQ, BQ)
i = idx(lambda x: x.strip().startswith('(set %sself.EN_F%s ' % (BQ, BQ)), 'enf'); rep(i, '(> (%s %s %s) 0.3)' % (K('Dot_VectorVector'), INP, FWD), '(> (%s %s %s) 0.3)' % (K('Dot_VectorVector'), S('GR_RawIn'), FWD))
i = idx(lambda x: 'AC_Sph_Motion.CtA' + BQ in x, 'cta'); rep(i, S('CT_ReachA') + ' ' + S('SphMotion'), '(* %s (- 1.0 %s)) %s' % (S('CT_ReachA'), S('EN_F'), S('SphMotion')))
for s in ('L', 'R'):
    i = idx(lambda x: x.strip().startswith('(set %s/Game/Sphirus/Player/GASP/ABP_Sph_Body_GASP.Palm%s%s (' % (BQ, s, BQ)), 'palm' + s)
    rep(i, '(> %s %s)) _asabp_sph_body_gasp)' % (S('EN_A' + s), S('CT_ReachA')), '(> (+ %s %s) %s)) _asabp_sph_body_gasp)' % (S('EN_A' + s), S('EN_F'), S('CT_ReachA')))
i = idx(lambda x: x.strip().startswith('(bind _returnvalue_') and ' (+ %s (%s %s 0.0' % (S('CT_StandOff'), K('SelectFloat'), S('CT_KneeExtra')) in x, 'standoff')
rep(i, '(+ %s (%s' % (S('CT_StandOff'), K('SelectFloat')), '(+ (%s %s 150.0 350.0 %s %s) (%s' % (K('MapRangeClamped'), SP, S('CT_StandOffW'), S('CT_StandOff'), K('SelectFloat')))
i = idx(lambda x: x.strip().startswith('(set %sself.LG_EndT%s (/ 2.15 ' % (BQ, BQ)), 'endT'); rep(i, '(/ 2.15 ', '(/ %s ' % S('HC_End'))
# stop glide
ev = idx(lambda x: x.startswith('(event %sEnhancedInput|/Game/Sphirus/Player/Input/IA_Sph_Move%s' % (BQ, BQ)), 'moveev')
t = [k for k in range(ev, ev + 12) if L[k].strip() == SET('GR_RawY', '_y')]; assert len(t) == 1; t = t[0]
E[t] = L[t] + NL + ind(t) + SET('GL_T', '0.0')
c = [k for k in range(ev, ev + 24) if L[k].strip() == '(:%sCompleted%s' % (BQ, BQ)]; assert len(c) == 1; c = c[0]; b = ind(c) + '  '
VEL = '(%sself.GetVelocity%s)' % (BQ, BQ)
E[c] = NL.join([L[c], b + '(if (and (and (> %s 0.5) (> %s %s)) (%sNavMovementComponent.IsMovingOnGround%s %s))' % (S('GL_On'), SP, S('GL_V0'), BQ, BQ, CM),
                b + '  ' + SET('GL_T', S('GL_Dur')), b + '  ' + SET('GL_Dir', '(%s (%s (.x %s) (.y %s) 0.0))' % (K('Normal'), K('MakeVector'), VEL, VEL)) + ')'])
a = idx(lambda x: x.strip() == SET('LG_Cool', '(- %s DeltaSeconds)' % S('LG_Cool')), 'tickanchor'); b = ind(a)
E[a] = NL.join([b + '(if (> %s 0.0)' % S('GL_T'), b + '  ' + SET('GL_T', '(- %s DeltaSeconds)' % S('GL_T')),
                b + '  (if (and (and (not (%sself.GR_StopHold%s)) (<= %s 0.0)) (and (%sNavMovementComponent.IsMovingOnGround%s %s) (< %s 0.5)))' % (BQ, BQ, S('CT_LockT'), BQ, BQ, CM, S('CT_State')),
                b + '    (%sself.AddMovementInput%s %s (%s %s 0.0 %s %s %s))))' % (BQ, BQ, S('GL_Dir'), K('MapRangeClamped'), S('GL_T'), S('GL_Dur'), S('GL_S1'), S('GL_S0')), L[a]])
edits = []; used = set()
for i in sorted(E, reverse=True):
    if i in used: continue
    o, n, k = L[i], E[i], i
    while d.count(o) != 1:
        k -= 1; assert i - k < 6, (i, L[i][:100]); o = L[k] + NL + o; n = E.get(k, L[k]) + NL + n; used.add(k)
    edits.append({'oldString': o, 'newString': n})
edits.reverse()
for e in edits: assert d.count(e['oldString']) == 1, e['oldString'][:140]
if OFF:
    print('DRY', len(edits), [e['newString'].count('(') - e['newString'].count(')') - e['oldString'].count('(') + e['oldString'].count(')') for e in edits])
    [print(e['newString'][:260]) for e in edits[-3:]]; sys.exit()
r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rv['revision'], 'scope': '', 'edits': edits})
print('EDIT', len(edits), 'ok' if not (isinstance(r2, dict) and r2.get('isError')) else str(r2)[:3000])
print('R20B', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:600])

# m_r21b_mcp.py (MCP, in-memory; --vars first, then the edit; --offline dry-runs on Saved/UE59Work/r21/pawn_dsl_b.txt; --nosz skips part 2):
#  1 PALM ROTATION (d20h_press: forearm toward the wall, fingers pointing back out of it = reversed hand). Measured: with
#    MakeRotFromXY(X = wanted finger axis, Y = wall normal) the visible fingers follow the Y input, so the finger axis of the hand bone is
#    its Y axis (mirrored on the right). New: MakeRotFromYX(Y = finger direction x EN_PY, X = wall normal x EN_PX), right hand mirrored;
#    EN_PX / EN_PY are test switches (palm side found by measurement, hk_body20 index / pinky bones).
#  2 STEP SMOOTHING moved out of the actor tick (runs BEFORE the movement component: the pop was absorbed one frame late = double spike,
#    stairs jitter p95 11.7 -> 18.3) into a handler of OnCharacterMovementUpdated (same frame as the step).
#  3 TRIP FALL: the level-3 trip played the stand-to-prone-crawl transition (reads as getting into position, user). Now the physics fall
#    (FL_*: ragdoll impulse + get-up) takes it.
import json, sys, os
OFF = '--offline' in sys.argv; VARS = '--vars' in sys.argv; NOSZ = '--nosz' in sys.argv; HERE = os.path.dirname(os.path.abspath(__file__))
if not OFF:
    sys.path.insert(0, os.path.join(HERE, '..', 'ClaudeUnreal_20261105')); import umcp; umcp.init(); umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
NL = chr(10); BQ = chr(96); PA = '/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player'; BP = PA + '.BP_HybridA_Player'
NEWF = ['EN_PX', 'EN_PY', 'FL_TripK', 'CR_A', 'CR_ArmX', 'CR_K']; NEWB = ['SZ_Bound']
if VARS:
    have = json.dumps(T('BlueprintToolsets.BlueprintToolset.ListVariables', {'blueprint': {'refPath': BP}}))
    for n, ty in [(x, 'float') for x in NEWF] + [(x, 'bool') for x in NEWB]:
        if '"%s"' % n not in have:
            T('BlueprintToolsets.BlueprintToolset.AddVariable', {'blueprint': {'refPath': BP}, 'name': n, 'typeName': ty})
            T('BlueprintToolsets.BlueprintToolset.SetVariableInstanceEditable', {'blueprint': {'refPath': BP}, 'variableName': n, 'bInstanceEditable': True})
    print('VARS', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:120]); sys.exit()
def K(f): return BQ + 'KismetMathLibrary.' + f + BQ
def S(v): return '(' + BQ + 'self.' + v + BQ + ')'
def SET(v, e): return '(set %sself.%s%s %s)' % (BQ, v, BQ, e)
def SEL(a, b, c): return '(%s %s %s %s)' % (K('SelectFloat'), a, b, c)
def MV(x, y, z): return '(%s %s %s %s)' % (K('MakeVector'), x, y, z)
def SOCK(c, b): return '(%sSceneComponent.GetSocketLocation%s %s "%s")' % (BQ, BQ, S(c), b)
CM = S('CharacterMovement'); LOC = '(%sself.K2_GetActorLocation%s)' % (BQ, BQ); VEL = '(%sself.GetVelocity%s)' % (BQ, BQ); FWD = '(%sself.GetActorForwardVector%s)' % (BQ, BQ)
GROUND = '(%sNavMovementComponent.IsMovingOnGround%s %s)' % (BQ, BQ, CM)
rv = {'dsl': open(os.path.join(HERE, '..', '..', 'Saved', 'UE59Work', 'r21', 'pawn_dsl_b.txt'), encoding='utf8').read(), 'revision': ''} if OFF else T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': ''})['content']['returnValue']
d = rv['dsl']; L = d.split(NL)
if 'self.EN_PX' + BQ in d: print('R21B already'); sys.exit()
E = {}
def idx(pred, what, n=1):
    m = [i for i, x in enumerate(L) if pred(x)]; assert len(m) == n, (what, len(m)); return m if n > 1 else m[0]
def ind(i): return L[i][:len(L[i]) - len(L[i].lstrip())]
def span(s, start):
    dep = 0
    for k in range(start, len(s)):
        if s[k] == '(': dep += 1
        elif s[k] == ')':
            dep -= 1
            if dep == 0: return k + 1
    raise AssertionError('paren')
# 1 palm rotation
for s, up, sg in (('L', 'upperarm_l', '1.0'), ('R', 'upperarm_r', '-1.0')):
    i = idx(lambda x: x.strip().startswith('(set %s/Game/Sphirus/Player/GASP/ABP_Sph_Body_GASP.Palm%s%s (' % (BQ, s, BQ)), 'palm' + s); ln = L[i]
    a0 = '(%s (' % K('SelectRotator'); p0 = ln.index(a0) + len(a0) - 1; p1 = span(ln, p0)          # first argument = the EN rotation
    assert ln[p0:p1].startswith('(%s ' % K('MakeRotFromXY')) and 'EN_T' + s in ln[p0:p1], ln[p0:p0 + 80]
    N2 = '(%s %s)' % (K('Vector_Normal2D'), S('EN_N' + s))
    A = '(+ (- %s %s) %s)' % (S('EN_T' + s), SOCK('Manny', up), MV('0.0', '0.0', '(* 400.0 %s)' % S('EN_F')))
    FD = '(%s (- %s (* %s (%s %s %s))))' % (K('Normal'), A, N2, K('Dot_VectorVector'), A, N2)
    new = '(%s (* %s (* %s %s)) (* %s (* %s %s)))' % (K('MakeRotFromYX'), FD, sg, S('EN_PY'), N2, sg, S('EN_PX'))
    E[i] = ln[:p0] + new + ln[p1:]
# 2 step smoothing after the movement update
a = idx(lambda x: x.strip() == SET('SZ_Prev', S('SZ_Off')), 'szprev'); blk = L[a:a + 4]
assert blk[3].strip().startswith('(%sSceneComponent.K2_AddRelativeLocation%s' % (BQ, BQ)) and 'SZ_Off' in blk[3], blk[3][:80]
if not NOSZ:
    for k in range(a + 1, a + 4): E[k] = None
    E[a] = None
    b = idx(lambda x: x.strip() == SET('GR_RRBound', 'true'), 'rrbound'); bi = ind(b)
    E[b] = NL.join([L[b], bi + '(if (not (%sself.SZ_Bound%s))' % (BQ, BQ),
                    bi + '  (add %sCharacter.OnCharacterMovementUpdated%s self (%s|CreateDelegate%s :!event %sGR_PostMove%s)))' % (BQ, BQ, BQ, BQ, BQ, BQ),
                    bi + SET('SZ_Bound', 'true')])
    ev = ['', '(event %sGR_PostMove%s' % (BQ, BQ), '  (params (DeltaSeconds :type "Float (single-precision)") (OldLocation :type "Vector Structure") (OldVelocity :type "Vector Structure"))'] + ['  ' + x.strip() for x in blk]
    ev[-1] = ev[-1] + ')'
    f = idx(lambda x: x.startswith('(fn %sGR_ApplyOutfit%s' % (BQ, BQ)), 'fnanchor')
    assert L[f - 1].strip() == '', repr(L[f - 1])
    E[f] = NL.join(ev[1:]) + NL + NL + L[f]
# 3 trip fall -> physics fall
i = idx(lambda x: 'SphF_am_Stand_Trans_ProneCrawl.SphF_am_Stand_Trans_ProneCrawl' in x, 'prone'); core = L[i].strip(); close = core[len(core.rstrip(')')) + 1:] if False else None
pe = core.index('(%sself.CT_FallStart%s))' % (BQ, BQ)) + len('(%sself.CT_FallStart%s))' % (BQ, BQ)); close = core[pe:]; b = ind(i)
E[i] = NL.join([b + SET('FL_Imp', '(+ (* %s %s) %s)' % (FWD, S('FL_TripK'), MV('0.0', '0.0', '30.0'))), b + SET('FL_Fire', '1.0'), b + SET('CT_State', '0'), b + SET('CT_LockT', '0.0') + close])
# 4 landing without input: decelerating walk-heavy landing instead of the running stumble (replaces the retired roll branch)
JUMP = '/Game/Characters/UEFN_Mannequin/Animations/Jump/M_Neutral_Jump_F_Land_'
for ft in ('L', 'R'):
    i = idx(lambda x: 'SphA_LandRoll_%s.SphA_LandRoll_%s' % (ft, ft) in x, 'roll' + ft)
    E[i] = L[i].replace('/Game/Sphirus/Player/Anim/Air/SphA_LandRoll_%s.SphA_LandRoll_%s' % (ft, ft), JUMP + 'Walk_Heavy_%sfoot.M_Neutral_Jump_F_Land_Walk_Heavy_%sfoot' % (ft, ft))
    c = i - 1; cc = '(> (* -1.0 (.z %s)) %s)' % (VEL, S('LS_VR')); assert L[c].count(cc) == 1 and L[c].strip().endswith(cc), L[c]
    E[c] = L[c].replace(cc, '(or %s (< (%s %s) 0.1))' % (cc, K('VSize'), S('GR_RawIn')))
# 5 crouch arm offset (user photo: hands held far forward while crouched)
DT = '(%s %s 0.004 0.05)' % (K('FClamp'), S('GR_PDt'))
for sd in ('L', 'R'):
    i = idx(lambda x: x.strip().startswith('(set %s/Game/Sphirus/Player/GASP/ABP_Sph_Body_GASP.VI_Arm%s%s ' % (BQ, sd, BQ)), 'viarm' + sd)
    o = '(%s %s %s)' % (K('MakeVector'), S('RA_X' + sd), S('RA_Y' + sd)); assert L[i].count(o) == 1, L[i][:200]
    E[i] = L[i].replace(o, '(%s (+ %s (* %s %s)) %s)' % (K('MakeVector'), S('RA_X' + sd), S('CR_A'), S('CR_ArmX'), S('RA_Y' + sd)))
    if sd == 'L': E[i] = ind(i) + SET('CR_A', '(%s %s %s %s %s)' % (K('FInterpTo'), S('CR_A'), SEL('1.0', '0.0', '(%sself.bIsCrouched%s)' % (BQ, BQ)), DT, S('CR_K'))) + NL + E[i]
edits = []; used = set()
for i in sorted(E, reverse=True):
    if i in used: continue
    if E[i] is None:                                   # deleted line: merge into the previous kept line
        k = i - 1
        while k in E and E[k] is None: k -= 1
        o = NL.join(L[k:i + 1]); n = E.get(k, L[k])
        for q in range(k, i + 1): used.add(q)
        # extend over following deleted lines already handled (reverse order -> i is the last of its run)
        edits.append({'oldString': o, 'newString': n}); continue
    o, n, k = L[i], E[i], i
    while d.count(o) != 1:
        k -= 1; assert i - k < 6, (i, L[i][:100]); o = L[k] + NL + o; n = E.get(k, L[k]) + NL + n; used.add(k)
    edits.append({'oldString': o, 'newString': n})
edits.reverse()
for e in edits: assert d.count(e['oldString']) == 1, e['oldString'][:120]
if OFF:
    print('DRY', len(edits), [e['newString'].count('(') - e['newString'].count(')') - e['oldString'].count('(') + e['oldString'].count(')') for e in edits])
    [print('---' + NL + e['newString'][:420]) for e in edits]; sys.exit()
r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rv['revision'], 'scope': '', 'edits': edits})
print('EDIT', len(edits), 'ok' if not (isinstance(r2, dict) and r2.get('isError')) else str(r2)[:3000])
print('R21B', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:600])

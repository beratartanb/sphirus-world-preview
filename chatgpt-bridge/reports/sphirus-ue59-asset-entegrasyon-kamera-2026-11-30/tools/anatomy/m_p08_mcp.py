# m_p08_mcp.py (2026-12-01, open items of the visual pass): BP_HybridA_Player traversal contact layer v2. --vars first, then run without args.
# 1. FEET: during traversal (TZ_W) the visible feet are pinned to the driver feet (FootA* >= TZ_W; FootT* base already is the driver foot), so the
#    knee guard below has a fixed foot. Zone flag TZ_FootWall: a planted foot (ball speed 15..60 cm/s -> 1..0) is pushed along the actor forward
#    until the toe (ball + 8 cm) touches the surface in front (trace 40 cm): TZ_FWL / TZ_FWR in cm (wall climb clip: toes hang 19-22 cm off a flat wall).
# 2. KNEE GUARD: trace visible hip -> visible knee + 7 cm. Depth inside geometry drives an integrator TZ_KSL / TZ_KSR (0..40 cm, equilibrium at 1 cm
#    of the probe = knee joint 6 cm clear); ABP KneeOL / KneeOR = that distance sideways (outward) in calf bone space: the knee turns out of the
#    surface instead of passing through it (visible thigh is 5.4 cm longer than the driver's).
# 3. HAND SNAP: zone rung lattice TZ_SnapZ0 (world z of a rung top) / TZ_SnapP (pitch) / TZ_SnapO (finger bone over the rung top): a planted hand is
#    moved vertically to the nearest rung (max 9 cm): TZ_HZL / TZ_HZR added to the hand pin target.
# 4. FINGERS PER HAND: TZ_GripW (left) / TZ_GripWR (right) from each hand's own planted state; GR_Posture writes HandGripWR / HandOpenWR.
import sys
sys.path.insert(0, r'C:\Users\berat\Documents\Unreal Projects\sphirus_UE59\Tools\ClaudeUnreal_20261105'); import umcp; umcp.init(); umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
PA = '/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player'; BP = PA + '.BP_HybridA_Player'; BQ = chr(96); DQ = chr(34); NL = chr(10)
ABP = '/Game/Sphirus/Player/GASP/ABP_Sph_Body_GASP.'
def q(s): return s.replace("'", BQ)
def P(*a): print(*a, flush=True)
if '--vars' in sys.argv:
    for n in ('TZ_GripWR', 'TZ_KSL', 'TZ_KSR', 'TZ_FootWall', 'TZ_FWL', 'TZ_FWR', 'TZ_SnapZ0', 'TZ_SnapP', 'TZ_SnapO', 'TZ_HZL', 'TZ_HZR'):
        P(n, str(T('BlueprintToolsets.BlueprintToolset.AddVariable', {'blueprint': {'refPath': BP}, 'name': n, 'typeName': 'float'}))[:70])
    for n in ('TZ_FPL', 'TZ_FPR'): P(n, str(T('BlueprintToolsets.BlueprintToolset.AddVariable', {'blueprint': {'refPath': BP}, 'name': n, 'typeName': 'Vector'}))[:70])
    P('COMPILE', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:200]); sys.exit(0)
def rd(S):
    r = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': S}); rv = r['content']['returnValue']; return rv['dsl'], rv['revision']
def wr(S, rev, edits, tag):
    r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rev, 'scope': S, 'edits': [{'oldString': a, 'newString': b} for a, b in edits]})
    bad = isinstance(r2, dict) and r2.get('isError'); P('P08', tag, 'ok' if not bad else str(r2)[:1800]); return not bad
def one(d, key):
    l = [x for x in d.split(NL) if q(key) in x]; assert len(l) == 1, (key, len(l)); return l[0]
dt = "('KismetMathLibrary.FClamp' ('self.GR_PDt') 0.004 0.05)"; fwd = "('self.GetActorForwardVector')"; rgt = "('self.GetActorRightVector')"
def sD(b): return "('SceneComponent.GetSocketLocation' ('self.Mesh') " + DQ + b + DQ + ")"
def sV(b): return "('SceneComponent.GetSocketLocation' ('self.Manny') " + DQ + b + DQ + ")"
def hit(h): return "('.ImpactPoint' ('GameplayStatics.BreakHitResult' %s))" % h
STEP = [a for a in sys.argv[1:] if not a.startswith('-')] or ['foot', 'posture']
if 'foot' in STEP:
    S = 'EventGraph/GR_Foot'; d, rev = rd(S); E = []
    if 'self.TZ_KSL' in d: P('P08 foot already')
    else:
        old = one(d, "(set 'self.TZ_Spd' "); ind = old[:len(old) - len(old.lstrip())]; add = []
        for X, s, sg in (('L', 'l', '-1.0'), ('R', 'r', '1.0')):
            ball = sD('ball_' + s); hip = sV('thigh_' + s); knee = sV('calf_' + s); end = "(+ %s (* ('KismetMathLibrary.Normal' (- %s %s)) 7.0))" % (knee, knee, hip)
            spd = "(/ ('KismetMathLibrary.VSize' (- %s ('self.TZ_H%s'))) %s)" % (sD('hand_' + s), X, dt)
            add.append("(bind (_tzh_f%s _tzo_f%s) ('KismetSystemLibrary.LineTraceSingle' %s (+ %s (* %s 40.0))))" % (s, s, ball, ball, fwd))
            add.append("(set 'self.TZ_FW%s' ('KismetMathLibrary.FInterpTo' ('self.TZ_FW%s') (* (* ('self.TZ_W') ('self.TZ_FootWall')) (* ('KismetMathLibrary.MapRangeClamped' (/ ('KismetMathLibrary.VSize' (- %s ('self.TZ_FP%s'))) %s) 15.0 60.0 1.0 0.0) ('KismetMathLibrary.SelectFloat' ('KismetMathLibrary.FClamp' (- ('KismetMathLibrary.VSize' (- %s %s)) 8.0) 0.0 24.0) 0.0 _tzo_f%s))) %s 10.0))" % (X, X, ball, X, dt, hit('_tzh_f' + s), ball, s, dt))
            add.append("(set 'self.TZ_FP%s' %s)" % (X, ball))
            add.append("(bind (_tzh_k%s _tzo_k%s) ('KismetSystemLibrary.LineTraceSingle' %s %s))" % (s, s, hip, end))
            add.append("(set 'self.TZ_KS%s' ('KismetMathLibrary.FClamp' (+ ('self.TZ_KS%s') (* (* (- ('KismetMathLibrary.SelectFloat' ('KismetMathLibrary.FMin' ('KismetMathLibrary.VSize' (- %s %s)) 8.0) 0.0 _tzo_k%s) 1.0) 40.0) %s)) 0.0 (* 40.0 ('self.TZ_W'))))" % (X, X, end, hit('_tzh_k' + s), s, dt))
            add.append("(set '%sKneeO%s' ('KismetMathLibrary.LessLess_VectorRotator' (* %s (* %s ('self.TZ_KS%s'))) ('SceneComponent.GetSocketRotation' ('self.Mesh') %scalf_%s%s)) _asabp_sph_body_gasp)" % (ABP, X, rgt, sg, X, DQ, s, DQ))
            add.append("(set 'self.TZ_HZ%s' ('KismetMathLibrary.FInterpTo' ('self.TZ_HZ%s') (* (* (* ('self.TZ_W') ('KismetMathLibrary.SelectFloat' 1.0 0.0 (> ('self.TZ_SnapP') 1.0))) ('KismetMathLibrary.MapRangeClamped' %s 15.0 60.0 1.0 0.0)) ('KismetMathLibrary.FClamp' (- (* ('self.TZ_SnapP') 0.5) ('KismetMathLibrary.Percent_FloatFloat' (+ (- (- (.z %s) ('self.TZ_SnapO')) ('self.TZ_SnapZ0')) (* ('self.TZ_SnapP') 200.5)) ('KismetMathLibrary.FMax' ('self.TZ_SnapP') 1.0))) -9.0 9.0)) %s 12.0))" % (X, X, spd, sD('middle_02_' + s), dt))
            add.append("(set 'self.TZ_GripW%s' ('KismetMathLibrary.FInterpTo' ('self.TZ_GripW%s') (* (* ('self.TZ_Grip') ('self.TZ_W')) ('KismetMathLibrary.MapRangeClamped' %s 15.0 60.0 1.0 0.0)) %s 8.0))" % ('' if X == 'L' else 'R', '' if X == 'L' else 'R', spd, dt))
        E.append((old, NL.join(ind + q(a) for a in add) + NL + old))
        E.append((one(d, "(set 'self.TZ_GripW' "), ind + q("(set 'self.TZ_Spd' ('self.TZ_Spd'))")))      # the shared grip line is replaced (per hand above)
        for X in ('L', 'R'):
            o = one(d, "(set 'self.TZ_X%s' " % X); head = q("(set 'self.TZ_X%s' " % X); assert o.rstrip().endswith(')')
            E.append((o, o.replace(head, head + q("(+ ('KismetMathLibrary.MakeVector' 0.0 0.0 ('self.TZ_HZ%s')) " % X)).rstrip() + ')'))
            tail = ' _asabp_sph_body_gasp)'
            o = one(d, "(set '%sFootT%s' " % (ABP, X)); head = q("(set '%sFootT%s' " % (ABP, X)); assert o.rstrip().endswith(tail)
            E.append((o, o.rstrip()[:-len(tail)].replace(head, head + q("(+ (* %s ('self.TZ_FW%s')) " % (fwd, X))) + ')' + tail))
            o = one(d, "(set '%sFootA%s' " % (ABP, X)); head = q("(set '%sFootA%s' " % (ABP, X)); assert o.rstrip().endswith(tail)
            E.append((o, o.rstrip()[:-len(tail)].replace(head, head + q("('KismetMathLibrary.FMax' ('self.TZ_W') ")) + ')' + tail))
        wr(S, rev, E, 'foot')
if 'posture' in STEP:
    S = 'EventGraph/GR_Posture'; d, rev = rd(S); E = []
    if 'HandGripWR' in d: P('P08 posture already')
    else:
        for v, sub in (('HandGripW', ('self.TZ_GripW', 'self.TZ_GripWR')), ('HandOpenW', None)):
            o = one(d, "(set '%s%s' " % (ABP, v)); n = o.replace(q("'%s%s'" % (ABP, v)), q("'%s%sR'" % (ABP, v)))
            if sub: assert q("('%s')" % sub[0]) in n, v; n = n.replace(q("('%s')" % sub[0]), q("('%s')" % sub[1]))
            E.append((o, o + NL + n))
        wr(S, rev, E, 'posture')
P('P08 COMPILE', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:300])

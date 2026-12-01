# contact_solve.py [clip ...]: OFFLINE contact plan of a driver clip for the visible body (ABP_Sph_Body_GASP applies it from the clip's curves).
# Inputs: the isolated samples of iso_make.txt (src = driver clip, fk = pure-FK retarget on the visible body; both in the clip frame).
# Rule (one rule for every clip):
#   contact c (hand / foot) = the SOURCE effector is still in the world for a while (and there is evidence that it carries load),
#   w_c(t) = smooth 0..1 contact weight,  r_c(t) = source_c - FK_c  (where the visible body's own pose would put the effector vs the driver),
#   body shift  D(t) = sum(k_c w_c r_c) / (sum(k_c w_c) + lambda)          (hands k = 2, feet k = 0.5: the body hangs from / stands on its contacts),
#   goal_c(t)   = lerp(FK_c + D, source_c, w_c)                            (free limb: source joint angles; contact: the driver's contact point).
# Output: Saved/UE59Work/found/plan/<clip>.json  {fps, n, curves: {CtPelX/Y/Z (component space), CtFLX/Y/Z, CtFRX/Y/Z (foot bone space), CtAL, CtAR (hand contact weight), CtOL, CtOR (flat hand on a low surface)},
#   plants, pred: predicted knee / elbow error vs the source after the solve}
import sys, json, math, os, glob, re
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, r'C:\Users\berat\Documents\Unreal Projects\sphirus_UE59\Tools\Anatomy_20261201')
import an, iso_cmp as C
OUT = os.path.join(os.path.dirname(C.W), 'plan'); os.makedirs(OUT, exist_ok=True)
FPS = 30.0; KH = 2.0; KF = 0.5; LAM = 0.5
# Families where a body that holds still is still hanging on its contacts (kinematics cannot tell a resting contact from a resting free limb):
#  FOUR  = both hands and both feet are on holds whenever they are still;  HANDS = the hands hold, the feet hang free while the hands are overhead.
FOUR = re.compile(r'Ladder_Climb|Ladder_Slide|Wall_Climb|Pole_Climb|BracedHang|DropDownToClimb|Climb_Leap|Climb_LeftHand|Climb_Start|Climb_End|4Limbs', re.I)
HANDS = re.compile(r'Freehang|Ledge_Climb|ZipLine|BarSwing|HitWall|LedgeGrab', re.I)
#  WALLF = the feet rest on a wall face / a pole: the contact is free ALONG the surface (vertical). The foot keeps the driver's distance to the wall
#  but rides lower / higher with the body, instead of the leg folding to reach the driver's exact foot height (seen: braced hang, knees pushed up
#  into the forearms because the taller body hangs 10 cm lower from the same hands). Ladders are NOT in it: a rung is a fixed hold.
WALLF = re.compile(r'BracedHang|Wall_Climb|Climb_Leap|Climb_LeftHand|Climb_Start|Climb_End|DropDownToClimb|4Limbs|Pole_Climb', re.I)
OVP = os.path.join(HERE, 'contact_overrides.json'); OVR = json.load(open(OVP)) if os.path.exists(OVP) else {}
def hann(xs, half):
    if half <= 0: return list(xs)
    k = [0.5 * (1 + math.cos(math.pi * i / (half + 1))) for i in range(-half, half + 1)]; n = len(xs); out = []
    for i in range(n):
        s = 0.0; ws = 0.0
        for j, kw in enumerate(k):
            q = min(n - 1, max(0, i + j - half)); s += kw * xs[q]; ws += kw
        out.append(s / ws)
    return out
def runs(flags, minlen, gap=1):
    out = []; i = 0; n = len(flags)
    while i < n:
        if flags[i]:
            j = i
            while j + 1 < n and (flags[j + 1] or any(flags[j + 2:j + 2 + gap])): j += 1
            while not flags[j]: j -= 1
            if j - i + 1 >= minlen: out.append((i, j))
            i = j + 1
        else: i += 1
    return out
def still(P, R, minlen):
    # maximal intervals in which the point stays within R cm of the interval's mean position (a contact that pivots a little still counts)
    n = len(P); out = []; i = 0
    while i < n:
        j = i; sm = list(P[i]); best = None
        while j + 1 < n:
            sm2 = [sm[a] + P[j + 1][a] for a in range(3)]; m = [x / (j + 2 - i) for x in sm2]
            if max(an.dist(P[k], m) for k in range(i, j + 2)) > R: break
            sm = sm2; j += 1
        if j - i + 1 >= minlen: out.append((i, j)); i = j + 1
        else: i += 1
    return out
def solve(c, write=True):
    A = C.load('src', c); B = C.load('fk', c)
    if not A or not B: return None
    n = min(len(A), len(B)); A = A[:n]; B = B[:n]
    def Pa(k, b): return A[k][b][:3]
    def Fw(k, b):   # FK position carried by the SOURCE root (what the game does: the capsule follows the driver's root motion)
        r = C.rel(B[k], b); p = an.qrot(A[k]['root'][3:], r); return [p[i] + A[k]['root'][i] for i in range(3)]
    def sp(b): return [0.0] + [an.dist(Pa(k, b), Pa(k - 1, b)) * FPS for k in range(1, n)]
    ov = {}
    for pat, o in OVR.items():
        if re.search(pat, c): ov.update(o)
    four = bool(FOUR.search(c)) and not HANDS.search(c) if 'four' not in ov else ov['four']; hands_fam = bool(HANDS.search(c)) or four; wallfeet = four; wallf = bool(WALLF.search(c)) if 'wallf' not in ov else ov['wallf']
    plants = {}; W = {}; dropped = []
    for s in 'lr':
        h = 'hand_' + s; cand = still([[(Pa(k, h)[a] + Pa(k, 'middle_01_' + s)[a]) / 2 for a in range(3)] for k in range(n)], 4.5, 5); keep = []
        for (i, j) in cand:
            rel0 = an.sub(Pa(i, 'pelvis'), Pa(i, h)); mv = max(an.dist(an.sub(Pa(k, 'pelvis'), Pa(k, h)), rel0) for k in range(i, j + 1))
            m = (i + j) // 2; over = Pa(m, h)[2] > Pa(m, 'head')[2] - 2.0
            gz = min(min(Pa(k, 'ball_l')[2], Pa(k, 'ball_r')[2]) for k in range(max(0, i - 15), min(n, j + 16))); low = Pa(m, h)[2] < gz + 14.0
            ev = ('move' if mv >= 8.0 else '') + ('over' if over else '') + ('low' if low else '')
            if hands_fam and not ev: ev = 'fam'
            if ev and ov.get('hands', 'auto') != 'none': keep.append((i, j, ev))
        if ov.get('hands') == 'all': keep = [(0, n - 1, 'all')]
        plants[h] = keep
    hang = [False] * n
    for k in range(n):
        hl = any(i <= k <= j and 'over' in e for i, j, e in plants['hand_l']); hr = any(i <= k <= j and 'over' in e for i, j, e in plants['hand_r']); hang[k] = hl and hr
    for s in 'lr':
        b = 'ball_' + s; cand = still([Pa(k, b) for k in range(n)], 3.0, 5); keep = []
        for (i, j) in cand:
            m = (i + j) // 2; mv = max(an.dist(an.sub(Pa(k, 'pelvis'), Pa(k, b)), an.sub(Pa(i, 'pelvis'), Pa(i, b))) for k in range(i, j + 1))
            dz = Pa(m, 'pelvis')[2] - Pa(m, b)[2]; dh = math.hypot(Pa(m, 'pelvis')[0] - Pa(m, b)[0], Pa(m, 'pelvis')[1] - Pa(m, b)[1]); under = dz >= 35.0 and dh <= 0.9 * dz
            hg = sum(1 for k in range(i, j + 1) if hang[k]) > 0.5 * (j - i + 1)
            ok = (mv >= 5.0 or under) if not hg else wallfeet
            if four: ok = True
            if ov.get('feet') == 'none': ok = False
            if ok: keep.append((i, j, ('move' if mv >= 5 else '') + ('under' if under else '') + ('hang' if hg else '')))
        if ov.get('feet') == 'all': keep = [(0, n - 1, 'all')]
        plants['foot_' + s] = keep
    # W = IK weight of the limb; WS = SUPPORT weight (the contact may shift the body). A hand supports when it hangs (over), rests on the ground level
    # (low), belongs to a climbing family, or stays put for >= 10 frames while the body moves. A short touch only places the hand.
    WS = {}
    for e in ('hand_l', 'hand_r', 'foot_l', 'foot_r'):
        f = [0.0] * n; g = [0.0] * n
        for i, j, ev in plants[e]:
            sup = e.startswith('foot') or any(t in ev for t in ('over', 'low', 'fam', 'all')) or (j - i + 1) >= 10
            for k in range(max(0, i - 2), min(n, j + 3)):
                f[k] = 1.0
                if sup: g[k] = 1.0
        W[e] = hann(f, 3); WS[e] = hann(g, 3)
        for i, j, ev in plants[e]:
            for k in range(i, j + 1): W[e][k] = 1.0
    bone = {'hand_l': 'hand_l', 'hand_r': 'hand_r', 'foot_l': 'foot_l', 'foot_r': 'foot_r'}
    R = {e: [an.sub(Pa(k, bone[e]), Fw(k, bone[e])) for k in range(n)] for e in W}
    D = []
    for k in range(n):
        sw = LAM; d = [0.0, 0.0, 0.0]
        for e in W:
            kw = (KH if e.startswith('hand') else KF) * WS[e][k]; sw += kw
            for i in range(3):
                if i == 2 and wallf and e.startswith('foot'): continue          # a wall foot does not hold the body's height
                d[i] += kw * R[e][k][i]
        D.append([x / sw for x in d])
    # REACH: a contact the limb cannot reach locks the limb straight (seen: mantle end, hands on the ledge, elbow 0 deg, hand 3 cm short).
    # Move the body toward any full-weight contact that is further than 97 % of the arm length (99.8 % of the leg length: a standing leg is straight) from its root joint, then smooth lightly and repeat.
    ROOTJ = {'hand_l': ('upperarm_l', 'lowerarm_l'), 'hand_r': ('upperarm_r', 'lowerarm_r'), 'foot_l': ('thigh_l', 'calf_l'), 'foot_r': ('thigh_r', 'calf_r')}
    def reach_pass():
        moved = 0.0
        for k in range(n):
            for it in range(6):
                worst = 0.0
                for e, (rj, mj) in ROOTJ.items():
                    w = WS[e][k]
                    if w < 0.5: continue
                    Lm = (an.dist(B[k][rj][:3], B[k][mj][:3]) + an.dist(B[k][mj][:3], B[k][e][:3])) * (0.97 if e.startswith('hand') else 0.998)
                    if wallf and e.startswith('foot'): continue
                    j = [Fw(k, rj)[i] + D[k][i] for i in range(3)]; v = an.sub(Pa(k, e), j); d = math.sqrt(sum(x * x for x in v))
                    if d > Lm:
                        g = (d - Lm) * min(1.0, (w - 0.5) * 2.0)
                        for i in range(3): D[k][i] += v[i] / d * g
                        worst = max(worst, g)
                moved = max(moved, worst)
                if worst < 0.05: break
        return moved
    rp = reach_pass()
    D = [list(d) for d in zip(*[hann([d[i] for d in D], 4) for i in range(3)])]          # one smoothing AFTER the reach pass: no fast body shift
    # A short hand touch (not a support) that the arm cannot reach from where the body is would lock the arm straight: such a touch is dropped
    # (the hand keeps the source arm pose). Seen as false contacts too: a hand that is momentarily still in the world during a running jump.
    for e in ('hand_l', 'hand_r'):
        keep = []
        for i, j, ev in plants[e]:
            sup = any(t in ev for t in ('over', 'low', 'fam', 'all')) or (j - i + 1) >= 10; okr = True
            if not sup:
                rj, mj = ROOTJ[e]
                for k in range(i, j + 1):
                    Lm = (an.dist(B[k][rj][:3], B[k][mj][:3]) + an.dist(B[k][mj][:3], B[k][e][:3])) * 0.97
                    if an.dist(Pa(k, e), [Fw(k, rj)[x] + D[k][x] for x in range(3)]) > Lm: okr = False; break
            if okr: keep.append([i, j, ev])
            else: dropped.append((e, i, j))
        if len(keep) != len(plants[e]):
            plants[e] = keep; f = [0.0] * n
            for i, j, ev in keep:
                for k in range(max(0, i - 2), min(n, j + 3)): f[k] = 1.0
            W[e] = hann(f, 3)
            for i, j, ev in keep:
                for k in range(i, j + 1): W[e][k] = 1.0
    Dc = [an.qrot(an.qinv(A[k]['root'][3:]), D[k]) for k in range(n)]
    pred = {'knee': {'planted': [], 'free': []}, 'elbow': {'planted': [], 'free': []}, 'pull': []}
    LIM = {'foot': ('thigh_%s', 'calf_%s', 'foot_%s', 'knee'), 'hand': ('upperarm_%s', 'lowerarm_%s', 'hand_%s', 'elbow')}
    for k in range(n):
        for e in W:
            s = e[-1]; t = LIM[e[:4]]; a, m, b = [x % s for x in t[:3]]
            L1 = an.dist(B[k][a][:3], B[k][m][:3]); L2 = an.dist(B[k][m][:3], B[k][b][:3])
            hip = [Fw(k, a)[i] + D[k][i] for i in range(3)]; fk = [Fw(k, b)[i] + D[k][i] for i in range(3)]; w = W[e][k]
            tg = list(Pa(k, b))
            if wallf and e.startswith('foot'): tg[2] += D[k][2]          # (prediction: per-frame shift; the baked value uses the plant mean)
            goal = [fk[i] + (tg[i] - fk[i]) * w for i in range(3)]; d = min(L1 + L2 - 0.05, max(abs(L1 - L2) + 0.05, an.dist(hip, goal)))
            flex = 180.0 - math.degrees(math.acos(max(-1.0, min(1.0, (L1 * L1 + L2 * L2 - d * d) / (2 * L1 * L2)))))
            src = C.ang(Pa(k, a), Pa(k, m), Pa(k, m), Pa(k, b)); st = 'planted' if w > 0.5 else 'free'
            pred[t[3]][st].append(flex - src)
            if w > 0.5: pred['pull'].append(an.dist(goal, fk))
    # runtime form (ABP_Sph_Body_GASP applies it after the retarget node, which keeps legs on the driver's feet and arms FK):
    #   pelvis += CtPel (component space);  foot IK (foot bone space) by CtF* = R_foot^-1 [(1 - w)(FK - src) - w D];  hand IK to the driver's hand bone, alpha CtAL / CtAR = w
    def qmul(a, b):
        ax, ay, az, aw = a; bx, by, bz, bw = b
        return [aw * bx + ax * bw + ay * bz - az * by, aw * by - ax * bz + ay * bw + az * bx, aw * bz + ax * by - ay * bx + az * bw, aw * bw - ax * bx - ay * by - az * bz]
    DZP = {}
    for e in ('foot_l', 'foot_r'):          # per plant: the mean vertical body shift over the plant (so the wall foot does not slide while the shift changes)
        z = [D[k][2] for k in range(n)]
        for i, j, ev in plants[e]:
            m = sum(D[k][2] for k in range(i, j + 1)) / (j - i + 1)
            for k in range(max(0, i - 3), min(n, j + 4)): z[k] = m
        DZP[e] = z
    cur = {}
    for nm in ('CtPel', 'CtFL', 'CtFR'):
        for ax in 'XYZ': cur[nm + ax] = []
    cur['CtAL'] = list(W['hand_l']); cur['CtAR'] = list(W['hand_r'])
    for e, nm in (('hand_l', 'CtOL'), ('hand_r', 'CtOR')):          # flat hand: the hand rests on a low surface (ground, block top it pushes on), not a hold
        f = [0.0] * n
        for i, j, ev in plants[e]:
            if 'low' in ev and 'over' not in ev and 'fam' not in ev:
                for k in range(max(0, i - 2), min(n, j + 3)): f[k] = 1.0
        cur[nm] = hann(f, 3)     # hands are closed loop at runtime: weight only, the target is the driver's hand bone
    for k in range(n):
        qa = A[k]['root'][3:]; qb = B[k]['root'][3:]; Dw0 = an.qrot(an.qinv(qa), [D[k][0], D[k][1], 0.0])     # body shift without its vertical part (wall feet)
        for i, ax in enumerate('XYZ'): cur['CtPel' + ax].append(Dc[k][i])
        for e, nm in (('foot_l', 'CtFL'), ('foot_r', 'CtFR')):
            src_c = an.qrot(an.qinv(qa), an.sub(Pa(k, e), A[k]['root'][:3])); fk_c = C.rel(B[k], e); w = W[e][k]
            if e.startswith('foot'):
                dd = an.qrot(an.qinv(qa), [D[k][0], D[k][1], D[k][2] - DZP[e][k]]) if wallf else Dc[k]      # wall foot: rides at the plant's own (constant) height offset
                v = [(1.0 - w) * (fk_c[i] - src_c[i]) - w * dd[i] for i in range(3)]
            else: v = [w * (src_c[i] - fk_c[i] - Dc[k][i]) for i in range(3)]
            qrel = qmul(an.qinv(qb), B[k][e][3:7]); ev = an.qrot(an.qinv(qrel), v)
            for i, ax in enumerate('XYZ'): cur[nm + ax].append(ev[i])
    wts = {e: [round(x, 3) for x in W[e]] for e in W}
    def st3(xs): return (round(sum(abs(x) for x in xs) / max(1, len(xs)), 1), round(max(xs, key=abs), 1) if xs else 0.0, len(xs))
    out = {'clip': c, 'fps': FPS, 'n': n, 'curves': {k: [round(x, 3) for x in v] for k, v in cur.items()}, 'plants': plants, 'w': wts, 'Dw': [[round(x, 2) for x in d] for d in D],
           'pred': {j: {st: st3(xs) for st, xs in v.items()} for j, v in pred.items() if j != 'pull'},
           'pull': (round(sum(pred['pull']) / max(1, len(pred['pull'])), 1), round(max(pred['pull']) if pred['pull'] else 0.0, 1)),
           'reach': round(rp, 1), 'dropped': dropped, 'dmax': round(max(math.sqrt(sum(x * x for x in d)) for d in D), 1), 'dspd': round(max([an.dist(D[k], D[k - 1]) * FPS for k in range(1, n)] or [0]), 1)}
    if write: json.dump(out, open(os.path.join(OUT, c + '.json'), 'w'))
    out['_raw'] = pred
    return out
if __name__ == '__main__':
    cs = [a for a in sys.argv[1:] if not a.startswith('-')] or sorted(os.path.basename(f)[:-5] for f in glob.glob(os.path.join(C.W, 'src', '*.json')))
    agg = {}; print('%-44s %4s | plants hL hR fL fR | knee planted / free (mean, max) | elbow planted / free | pull mean max | shift max speed' % ('clip', 'n'))
    for c in cs:
        o = solve(c)
        if not o: continue
        p = o['pred']; pl = o['plants']
        print('%-44s %4d | %2d %2d %2d %2d | %4.1f %5.1f  %4.1f %5.1f | %4.1f %5.1f  %4.1f %5.1f | %4.1f %5.1f | %5.1f %6.1f' % (c.replace('SphP_', '').replace('SphT_', '')[:44], o['n'], len(pl['hand_l']), len(pl['hand_r']), len(pl['foot_l']), len(pl['foot_r']),
              p['knee']['planted'][0], p['knee']['planted'][1], p['knee']['free'][0], p['knee']['free'][1], p['elbow']['planted'][0], p['elbow']['planted'][1], p['elbow']['free'][0], p['elbow']['free'][1], o['pull'][0], o['pull'][1], o['dmax'], o['dspd']))
        for j in ('knee', 'elbow'):
            for st in ('planted', 'free'): agg.setdefault((j, st), []).extend(abs(x) for x in o['_raw'][j][st])
    def pct(xs, q): xs = sorted(xs); return xs[min(len(xs) - 1, int(len(xs) * q))] if xs else 0.0
    for k, xs in sorted(agg.items()): print('ALL %-6s %-8s n %6d mean %5.1f p50 %5.1f p95 %5.1f max %5.1f' % (k[0], k[1], len(xs), sum(xs) / max(1, len(xs)), pct(xs, .5), pct(xs, .95), max(xs) if xs else 0))

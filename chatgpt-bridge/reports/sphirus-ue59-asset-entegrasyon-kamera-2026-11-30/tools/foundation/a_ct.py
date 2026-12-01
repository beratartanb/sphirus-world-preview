# a_ct.py <rec label> ...: contact / pose fidelity of the VISIBLE body in a recording (anat_rec rows: D = driver, V = visible), while a montage plays.
#  joint angles: knee and elbow flexion V - D (deg) on frames where the limb is free and where it is in contact;
#  contacts: every interval in which the contact plan (found/plan/<clip>.json) holds the hand / foot at full weight: how far the visible effector
#            wanders during it MORE than the driver's own bone does (slide, cm) and how far it sits from the driver's (offset, cm);
#  body shift: visible pelvis - driver pelvis (cm, mean of |dz| and range);  pop: largest per-frame change of (visible - driver) of pelvis / head / hands / feet.
# Output: one line per label + anat/ct_<label>.json
import sys, json, math, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, r'C:\Users\berat\Documents\Unreal Projects\sphirus_UE59\Tools\Anatomy_20261201')
import an
def ang(a, b, c, d):
    u = an.sub(b, a); v = an.sub(d, c); n = math.sqrt(sum(x * x for x in u) * sum(x * x for x in v))
    return math.degrees(math.acos(max(-1.0, min(1.0, sum(u[i] * v[i] for i in range(3)) / n)))) if n > 1e-6 else 0.0
def still(P, R, minlen):
    n = len(P); out = []; i = 0
    while i < n:
        j = i; sm = list(P[i])
        while j + 1 < n:
            sm2 = [sm[a] + P[j + 1][a] for a in range(3)]; m = [x / (j + 2 - i) for x in sm2]
            if max(an.dist(P[k], m) for k in range(i, j + 2)) > R: break
            sm = sm2; j += 1
        if j - i + 1 >= minlen: out.append((i, j)); i = j + 1
        else: i += 1
    return out
def pct(xs, q): xs = sorted(xs); return xs[min(len(xs) - 1, int(len(xs) * q))] if xs else 0.0
PLAN = 'C:/Users/berat/Documents/Unreal Projects/sphirus_UE59/Saved/UE59Work/found/plan'; _pl = {}
def plan(m):
    if m not in _pl:
        c = m.replace('AM_Z_', ''); _pl[m] = None
        for pre in ('SphP_', 'SphT_'):
            f = os.path.join(PLAN, pre + c + '.json')
            if os.path.exists(f): _pl[m] = json.load(open(f))
    return _pl[m]
def pw(r, e):     # contact weight of the plan for this recorded frame
    p = plan(r['mont'])
    if not p: return 0.0
    return p['w'][e][min(p['n'] - 1, max(0, int(round(r['mpos'] * 30))))]
LIMB = {'foot': ('thigh_%s', 'calf_%s', 'foot_%s'), 'hand': ('upperarm_%s', 'lowerarm_%s', 'hand_%s')}
def run(label, quiet=False):
    rows = [r for r in an.rec(label) if r.get('mont')]
    if len(rows) < 8: return None
    n = len(rows); res = {'n': n}; cont = {}
    for e in ('foot', 'hand'):
        for s in 'lr':
            if e == 'foot': P = [r['D']['ball_' + s] for r in rows]; R = 3.0
            else: P = [[(r['D']['hand_' + s][a] + r['D']['middle_01_' + s][a]) / 2 for a in range(3)] for r in rows]; R = 4.5
            f = [pw(r, e + '_' + s) >= 0.99 for r in rows]; iv = []; i = None      # contact = the plan holds it at full weight
            for k in range(n + 1):
                if i is not None and (k == n or not f[k] or rows[k]['mont'] != rows[i]['mont']):
                    if k - i >= 3: iv.append((i, k - 1))
                    i = None
                if k < n and f[k] and i is None: i = k
            cont[e + '_' + s] = (iv, f)
    ja = {'knee': {'c': [], 'f': []}, 'elbow': {'c': [], 'f': []}}; slide = {'foot': [], 'hand': []}; off = {'foot': [], 'hand': []}
    for e in ('foot', 'hand'):
        for s in 'lr':
            a, m, b = [x % s for x in LIMB[e]]; iv, f = cont[e + '_' + s]; nm = 'knee' if e == 'foot' else 'elbow'
            for k, r in enumerate(rows):
                d = ang(r['V'][a], r['V'][m], r['V'][m], r['V'][b]) - ang(r['D'][a], r['D'][m], r['D'][m], r['D'][b]); ja[nm]['c' if f[k] else 'f'].append(d)
                if f[k]: off[e].append(an.dist(r['V'][b], r['D'][b]))
            vb = 'ball_' + s if e == 'foot' else 'hand_' + s
            for i, j in iv:
                def wander(tag):
                    m0 = [sum(rows[k][tag][vb][x] for k in range(i, j + 1)) / (j - i + 1) for x in range(3)]; return max(an.dist(rows[k][tag][vb], m0) for k in range(i, j + 1))
                slide[e].append(wander('V') - wander('D'))        # how much MORE the visible effector wanders than the driver's own bone during the contact
    for nm in ja:
        for st in ('c', 'f'):
            xs = ja[nm][st]; res[nm + '_' + st] = (round(sum(abs(x) for x in xs) / max(1, len(xs)), 1), round(pct([abs(x) for x in xs], .95), 1), round(max(xs, key=abs), 1) if xs else 0.0, len(xs))
    for e in slide:
        res[e + '_slide'] = (round(pct(slide[e], .5), 1), round(max(slide[e]), 1) if slide[e] else 0.0, len(slide[e])); res[e + '_off'] = (round(pct(off[e], .5), 1), round(pct(off[e], .95), 1), round(max(off[e]), 1) if off[e] else 0.0)
    # POP: the largest frame-to-frame change of (visible - driver) for a bone = motion the visible body adds on top of the driver's own (cm / frame)
    pop = (0.0, '', 0)
    for b in ('pelvis', 'head', 'hand_l', 'hand_r', 'foot_l', 'foot_r'):
        for k in range(1, n):
            if rows[k]['t'] - rows[k - 1]['t'] > 0.12: continue
            d = an.dist(an.sub(rows[k]['V'][b], rows[k]['D'][b]), an.sub(rows[k - 1]['V'][b], rows[k - 1]['D'][b])) - 0.25 * an.dist(rows[k]['D'][b], rows[k - 1]['D'][b])   # a fast limb on a 5-25 % different body is not a pop
            if d > pop[0]: pop = (round(d, 1), b, k)
    res['pop'] = pop
    dz = [r['V']['pelvis'][2] - r['D']['pelvis'][2] for r in rows]; res['pel_dz'] = (round(min(dz), 1), round(sum(dz) / n, 1), round(max(dz), 1))
    json.dump(res, open(os.path.join(an.W, 'ct_%s.json' % label), 'w'))
    if not quiet:
        print('%-30s n %4d | knee contact %4.1f p95 %4.1f max %+5.1f free %4.1f p95 %4.1f max %+5.1f | elbow contact %4.1f p95 %4.1f max %+5.1f free %4.1f p95 %4.1f | foot slide p50 %3.1f max %4.1f (%d) off p95 %4.1f | hand slide p50 %3.1f max %4.1f (%d) off p95 %4.1f | pelvis dz %+5.1f..%+5.1f' % (
            label[:30], n, res['knee_c'][0], res['knee_c'][1], res['knee_c'][2], res['knee_f'][0], res['knee_f'][1], res['knee_f'][2], res['elbow_c'][0], res['elbow_c'][1], res['elbow_c'][2], res['elbow_f'][0], res['elbow_f'][1],
            res['foot_slide'][0], res['foot_slide'][1], res['foot_slide'][2], res['foot_off'][1], res['hand_slide'][0], res['hand_slide'][1], res['hand_slide'][2], res['hand_off'][1], res['pel_dz'][0], res['pel_dz'][2]))
    return res
if __name__ == '__main__':
    for l in sys.argv[1:]:
        try: run(l)
        except Exception as e: print(l, 'ERR', repr(e))

# jointq25.py <calib label> <label>...: signed knee / elbow bend about the parent bone's local axes. For each joint, the parent axis
# (X/Y/Z) whose signed bend is most consistent in the calibration walk is the hinge axis; its sign there = normal flexion. Reverse frame =
# bend of the opposite sign larger than 8 deg.
import json, math, ast, sys
R = 'C:/Users/berat/Documents/Unreal Projects/sphirus_UE59/Saved/Codex/Grip_20261106/rec/'
def dot(a, b): return sum(a[i] * b[i] for i in range(3))
def cross(a, b): return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]
J = (('knee_l', 'thigh_l', 'calf_l'), ('knee_r', 'thigh_r', 'calf_r'), ('elb_l', 'upperarm_l', 'lowerarm_l'), ('elb_r', 'upperarm_r', 'lowerarm_r'))
def bends(lab):
    out = []
    for r in json.load(open(R + lab + '.json'))['rows']:
        q = r['hook'].get('jq'); q = ast.literal_eval(q) if isinstance(q, str) else q
        if not q: continue
        row = {'t': r['t'], 'mode': r['hook'].get('mode')}
        for nm, p, c in J:
            P = q[p]; C = q[c]; ax = [P[0:3], P[3:6], P[6:9]]; cx = C[0:3]; px = P[0:3]
            cr = cross(px, cx); ang = math.degrees(math.atan2(math.sqrt(dot(cr, cr)), dot(px, cx)))
            row[nm] = [ang * (1 if dot(cr, a) >= 0 else -1) * (abs(dot([x / (math.sqrt(dot(cr, cr)) or 1) for x in cr], a))) for a in ax]
        out.append(row)
    return out
cal = bends(sys.argv[1]); H = {}
for nm, _, _ in J:
    best = None
    for k in range(3):
        v = [r[nm][k] for r in cal]; pos = sum(1 for x in v if x > 5); neg = sum(1 for x in v if x < -5)
        score = max(pos, neg) - min(pos, neg)
        if best is None or score > best[0]: best = (score, k, 1 if pos >= neg else -1)
    H[nm] = best[1:]
print('hinge axis/sign', H)
for lab in sys.argv[1:]:
    rows = bends(lab); n = max(len(rows), 1); res = []
    for nm, _, _ in J:
        k, sg = H[nm]; bad = [(round(r['t'], 2), round(-sg * r[nm][k], 0), r['mode']) for r in rows if -sg * r[nm][k] > 8]
        res.append('%s %.1f%% max %.0f' % (nm, 100.0 * len(bad) / n, max([b[1] for b in bad] or [0])) + (' (%s)' % ','.join(sorted({b[2] for b in bad}))[:30] if bad else ''))
    print('==', lab, ' | '.join(res))

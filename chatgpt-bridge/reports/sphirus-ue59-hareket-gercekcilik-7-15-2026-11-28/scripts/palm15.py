# palm15.py <label>...: per phase, visible (v) vs driver (d): palm normal yaw in the horizontal plane (0 = facing the body / medial,
# +90 = facing forward, -90 = backward), hand lateral gap from the thigh joint (cm, + = out), forearm lateral slope (lowerarm->hand, deg,
# + = hand out), hand speed p95 rel. pelvis, upper-arm "jelly" = RMS of the visible-minus-driver hand path after removing its 0.5 s mean.
import json, math, sys
R = 'C:/Users/berat/Documents/Unreal Projects/sphirus_UE59/Saved/Codex/Grip_20261106/rec/'
PH = [('idle0', 1.0, 4.0), ('walk', 5.5, 10.0), ('stopidle', 10.3, 14.0), ('jog', 15.5, 19.0), ('jogstop', 19.0, 21.0), ('idle2', 21.0, 22.0), ('sprint', 23.5, 27.0), ('sprstop', 27.0, 29.0), ('idle3', 29.5, 32.0)]
def sub(a, b): return [a[i] - b[i] for i in range(3)]
def cross(a, b): return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]
def pct(v, p): v = sorted(v); return v[min(len(v) - 1, int(p * len(v)))] if v else float('nan')
for lab in sys.argv[1:]:
    rows = [r for r in json.load(open(R + lab + '.json'))['rows'] if 'pa' in r['hook']]
    print('==', lab)
    for nm, t0, t1 in PH:
        seg = [r for r in rows if t0 <= r['t'] < t1]
        if not seg: continue
        out = []
        for s, sg in (('l', -1), ('r', 1)):
            res = {}
            for k in ('v', 'd'):
                yaws, gaps, fore, hs = [], [], [], []
                prev = None
                for r in seg:
                    P = r['hook']['pa'][k]
                    across = sub(P['index_01_' + s], P['pinky_01_' + s]); fing = sub(P['middle_01_' + s], P['hand_' + s])
                    n = cross(across, fing) if s == 'r' else cross(fing, across)
                    # medial direction for the left hand = +right (+y); right hand = -y
                    med = -sg; yaw = math.degrees(math.atan2(n[0], n[1] * med))
                    yaws.append(yaw); gaps.append((P['hand_' + s][1] - P['thigh_' + s][1]) * sg)
                    la = sub(P['hand_' + s], P['lowerarm_' + s]); fore.append(math.degrees(math.atan2(la[1] * sg, -la[2])))
                    hp = sub(P['hand_' + s], P['pelvis'])
                    if prev is not None: hs.append(math.dist(hp, prev) / max(r['t'] - pt, 1e-3))
                    prev = hp; pt = r['t']
                res[k] = (pct(yaws, .5), pct(gaps, .5), pct(fore, .5), pct(hs, .95))
            # jelly: visible-minus-driver hand offset, detrended by a 0.5 s moving mean, RMS
            off = [sub(r['hook']['pa']['v']['hand_' + s], r['hook']['pa']['d']['hand_' + s]) for r in seg]
            W = 15; jel = []
            for i in range(len(off)):
                lo, hi = max(0, i - W), min(len(off), i + W)
                m = [sum(o[j] for o in off[lo:hi]) / (hi - lo) for j in range(3)]
                jel.append(sum((off[i][j] - m[j]) ** 2 for j in range(3)))
            jr = math.sqrt(sum(jel) / len(jel))
            v, d = res['v'], res['d']
            out.append('%s palm %4.0f/%4.0f gap %4.1f/%4.1f fore %4.0f/%4.0f hspd %3.0f/%3.0f jel %4.2f' % (s, v[0], d[0], v[1], d[1], v[2], d[2], v[3], d[3], jr))
        print('  %-8s %s | %s' % (nm, out[0], out[1]))

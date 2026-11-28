# jelly15.py <label>...: hand (and elbow) acceleration / jerk RMS relative to the pelvis, visible vs driver, per phase; ratio > 1 = the
# visible arm moves with extra wobble the driver clip does not have.
import json, math, sys
R = 'C:/Users/berat/Documents/Unreal Projects/sphirus_UE59/Saved/Codex/Grip_20261106/rec/'
PH = [('idle0', 1.0, 4.0), ('walk', 5.5, 10.0), ('stopidle', 10.3, 14.0), ('jog', 15.5, 19.0), ('jogstop', 19.0, 21.0), ('sprint', 23.5, 27.0), ('sprstop', 27.0, 29.0), ('idle3', 29.5, 32.0)]
def sub(a, b): return [a[i] - b[i] for i in range(3)]
for lab in sys.argv[1:]:
    rows = [r for r in json.load(open(R + lab + '.json'))['rows'] if 'pa' in r['hook']]
    print('==', lab)
    for nm, t0, t1 in PH:
        seg = [r for r in rows if t0 <= r['t'] < t1]
        if len(seg) < 6: continue
        o = []
        for b in ('hand_l', 'hand_r', 'lowerarm_l', 'lowerarm_r'):
            res = {}
            for k in ('v', 'd'):
                P = [sub(r['hook']['pa'][k][b], r['hook']['pa'][k]['pelvis']) for r in seg]; T = [r['t'] for r in seg]
                V = [[(P[i + 1][j] - P[i][j]) / (T[i + 1] - T[i]) for j in range(3)] for i in range(len(P) - 1)]
                A = [[(V[i + 1][j] - V[i][j]) / (T[i + 1] - T[i]) for j in range(3)] for i in range(len(V) - 1)]
                J = [[(A[i + 1][j] - A[i][j]) / (T[i + 1] - T[i]) for j in range(3)] for i in range(len(A) - 1)]
                res[k] = (math.sqrt(sum(sum(x * x for x in a) for a in A) / len(A)), math.sqrt(sum(sum(x * x for x in a) for a in J) / len(J)))
            o.append('%s acc %5.0f/%5.0f (x%.2f) jerk x%.2f' % (b.replace('lowerarm', 'elb'), res['v'][0], res['d'][0], res['v'][0] / max(res['d'][0], 1), res['v'][1] / max(res['d'][1], 1)))
        print('  %-8s %s' % (nm, ' | '.join(o)))

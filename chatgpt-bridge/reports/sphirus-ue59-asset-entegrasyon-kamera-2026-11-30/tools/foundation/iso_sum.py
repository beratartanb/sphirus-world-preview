# iso_sum.py: summary of the isolated retarget test over all clips. Splits leg frames into PLANTED (source foot slower than 15 cm/s in the clip frame)
# and FREE (moving / airborne) and reports the knee / hip angle error of each retarget variant against the source, plus the foot position the
# variant gives relative to the source foot.
import sys, json, math, os, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, r'C:\Users\berat\Documents\Unreal Projects\sphirus_UE59\Tools\Anatomy_20261201')
import an, iso_cmp as C
def pct(xs, p): xs = sorted(xs); return xs[min(len(xs) - 1, int(len(xs) * p))] if xs else 0.0
cs = sorted(os.path.basename(f)[:-5] for f in glob.glob(os.path.join(C.W, 'src', '*.json')))
agg = {}; worst = []
for c in cs:
    src = C.load('src', c)
    for v in sys.argv[1:] or ('cur', 'fk'):
        R = C.load(v, c)
        if not R: continue
        n = min(len(R), len(src)); cw = 0.0
        for k in range(1, n):
            a = src[k]; b = R[k]; a0 = src[k - 1]
            for s in 'lr':
                sp = an.dist(a['foot_' + s][:3], a0['foot_' + s][:3]) * 30.0; st = 'planted' if sp < 15.0 else 'free'
                for j in ('knee', 'hip'):
                    bs = [x % s if '%' in x else x for x in C.J[j]]; e = abs(C.ang(*[C.P(b, x) for x in bs]) - C.ang(*[C.P(a, x) for x in bs]))
                    agg.setdefault((v, st, j), []).append(e)
                    if j == 'knee': cw = max(cw, e)
                agg.setdefault((v, st, 'footd'), []).append(an.dist(a['foot_' + s][:3], b['foot_' + s][:3]))
            for s in 'lr':
                sp = an.dist(a['hand_' + s][:3], a0['hand_' + s][:3]) * 30.0; st = 'planted' if sp < 15.0 else 'free'
                agg.setdefault((v, st, 'handd'), []).append(an.dist(a['hand_' + s][:3], b['hand_' + s][:3]))
                bs = [x % s for x in C.J['elbow']]; agg.setdefault((v, st, 'elbow'), []).append(abs(C.ang(*[C.P(b, x) for x in bs]) - C.ang(*[C.P(a, x) for x in bs])))
        worst.append((cw, v, c))
print('%-4s %-8s %-6s %7s %6s %6s %6s %6s' % ('var', 'state', 'what', 'n', 'mean', 'p50', 'p95', 'max'))
for k in sorted(agg):
    xs = agg[k]; print('%-4s %-8s %-6s %7d %6.1f %6.1f %6.1f %6.1f' % (k[0], k[1], k[2], len(xs), sum(xs) / len(xs), pct(xs, .5), pct(xs, .95), max(xs)))
for v in ('cur', 'fk'):
    w = sorted([x for x in worst if x[1] == v], reverse=True); print(v, 'clips with knee error > 20 deg:', sum(1 for x in w if x[0] > 20), 'of', len(w), '| worst:', ', '.join('%s %.0f' % (x[2].replace('SphP_', '').replace('SphT_', '')[:28], x[0]) for x in w[:8]))

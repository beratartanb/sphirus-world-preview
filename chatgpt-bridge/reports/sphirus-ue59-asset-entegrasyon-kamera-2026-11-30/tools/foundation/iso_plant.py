# iso_plant.py [variant]: planted-foot behaviour of a retarget variant. For every plant interval of the SOURCE foot (ball slower than 12 cm/s for
# >= 5 frames, in the clip frame): the variant's ball height against the source ball, and how far the variant's ball travels during the plant
#  (a) in its own retargeted clip frame (root motion as the retargeter scaled it), (b) carried by the SOURCE root (what the game does today:
#  the capsule follows the driver's root motion, scale 1), (c) carried by the source root motion scaled by S.
import sys, json, math, os, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, r'C:\Users\berat\Documents\Unreal Projects\sphirus_UE59\Tools\Anatomy_20261201')
import an, iso_cmp as C
v = sys.argv[1] if len(sys.argv) > 1 else 'fk'; SS = [float(x) for x in sys.argv[2:]] or [1.0, 1.03, 1.05, 1.075]
def pct(xs, p): xs = sorted(xs); return xs[min(len(xs) - 1, int(len(xs) * p))] if xs else 0.0
cs = sorted(os.path.basename(f)[:-5] for f in glob.glob(os.path.join(C.W, 'src', '*.json')))
dz = []; own = []; car = {s: [] for s in SS}; rs = []; per = []
for c in cs:
    A = C.load('src', c); B = C.load(v, c)
    if not B: continue
    n = min(len(A), len(B))
    tr_a = an.dist(A[0]['root'][:3], A[n - 1]['root'][:3]); tr_b = an.dist(B[0]['root'][:3], B[n - 1]['root'][:3])
    if tr_a > 50: rs.append(tr_b / tr_a)
    cw = 0.0
    for s in 'lr':
        b = 'ball_' + s; run = []
        def flush(run):
            global cw
            if len(run) < 5: return
            k0 = run[0]; k1 = run[-1]
            for k in run: dz.append(B[k][b][2] - A[k][b][2])
            own.append(an.dist(B[k0][b][:3], B[k1][b][:3]))
            for sc in SS:   # ball relative to the variant root, carried by the scaled source root
                def w(k): r = C.rel(B[k], b); q = A[k]['root'][3:]; p = an.qrot(q, r); return [p[i] + A[k]['root'][i] * sc for i in range(3)]
                d = an.dist(w(k0), w(k1)); car[sc].append(d)
                if sc == 1.0: cw = max(cw, d)
        for k in range(1, n):
            if an.dist(A[k][b][:3], A[k - 1][b][:3]) * 30.0 < 12.0: run.append(k)
            else: flush(run); run = []
        flush(run)
    per.append((cw, c))
print('variant', v, 'plants', len(own), '| root travel ratio variant/source: p50 %.3f min %.3f max %.3f (n %d)' % (pct(rs, .5), min(rs), max(rs), len(rs)))
print('ball height vs source ball: mean %+.1f p5 %+.1f p50 %+.1f p95 %+.1f' % (sum(dz) / len(dz), pct(dz, .05), pct(dz, .5), pct(dz, .95)))
print('slide during plant, own clip frame: p50 %.1f p95 %.1f max %.1f' % (pct(own, .5), pct(own, .95), max(own)))
for sc in SS: print('slide during plant, source root x %.3f: p50 %.1f p95 %.1f max %.1f' % (sc, pct(car[sc], .5), pct(car[sc], .95), max(car[sc])))
print('worst (scale 1):', ', '.join('%s %.0f' % (c.replace('SphP_', '').replace('SphT_', '')[:26], d) for d, c in sorted(per, reverse=True)[:8]))

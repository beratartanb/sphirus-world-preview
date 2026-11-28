# runarm.py <label>...: per gait and side, driver (raw clip) vs visible hand path relative to the pelvis in the actor frame (world pos,
# actor yaw): forward swing range, vertical range, lateral range, per-cycle amplitude CV and cross-cycle sd (cycles = driver foot_r fwd peaks).
import json, math, sys
R = 'C:/Users/berat/Documents/Unreal Projects/sphirus_UE59/Saved/Codex/Grip_20261106/rec/'
def gait(sp): return 'jog' if 300 < sp < 450 else 'sprint' if sp > 450 else None
for lab in sys.argv[1:]:
    rows = [r for r in json.load(open(R + lab + '.json'))['rows'] if r['hook'].get('cl')]
    def loc(r, k, base):
        c = r['hook']['cl']; y = math.radians(r['yaw']); f = (math.cos(y), math.sin(y)); rt = (-f[1], f[0])
        d = [c[k][i] - c[base][i] for i in range(3)]
        return (d[0] * f[0] + d[1] * f[1], d[0] * rt[0] + d[1] * rt[1], d[2])
    fy = [loc(r, 'frd', 'pd')[0] for r in rows]
    pk = [i for i in range(2, len(rows) - 2) if fy[i] == max(fy[i - 2:i + 3])]
    out = {}
    for a, b in zip(pk, pk[1:]):
        g = gait(math.hypot(rows[a]['vx'], rows[a]['vy']))
        if not g or b - a < 6 or b - a > 40 or g != gait(math.hypot(rows[b]['vx'], rows[b]['vy'])): continue
        for side, hk in (('L', 'hl'), ('R', 'hr')):
            for src, sfx, base in (('drv', 'd', 'pd'), ('vis', 'v', 'pv')):
                P = [loc(rows[i], hk + sfx, base) for i in range(a, b + 1)]
                cyc = [P[min(int(k * (len(P) - 1) / 19.0 + .5), len(P) - 1)] for k in range(20)]
                out.setdefault((g, side, src), []).append(cyc)
    print('==', lab)
    for k in sorted(out):
        cs = out[k]; n = len(cs)
        rng = lambda c, j: max(p[j] for p in c) - min(p[j] for p in c)
        fw = [rng(c, 0) for c in cs]; up = [rng(c, 2) for c in cs]; lt = [rng(c, 1) for c in cs]; m = sum(fw) / n
        sd = sum(math.sqrt(sum((c[i][j] - sum(cc[i][j] for cc in cs) / n) ** 2 for c in cs) / n) for i in range(20) for j in range(3)) / 60
        print('  %-6s %s %s n%2d | fwd %5.1f (CV %.2f) up %5.1f lat %5.1f | cross-cycle sd %.2f | fwd max %+5.1f min %+5.1f' % (k[0], k[1], k[2], n, m, math.sqrt(sum((x - m) ** 2 for x in fw) / n) / m, sum(up) / n, sum(lt) / n, sd, sum(max(p[0] for p in c) for c in cs) / n, sum(min(p[0] for p in c) for c in cs) / n))

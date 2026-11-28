# skinclear.py <label> [...]: hand vs body/garment surface clearance from hk_skin12 posed snapshots (engine python, no numpy).
# Per snapshot: vertex normals of each BODY subset (posed, from subset triangles); for every hand vertex the nearest surface vertex
# within 8 cm (3 cm grid) -> signed distance along that vertex normal (negative = hand vertex behind the surface = inside).
# Clearance per snapshot = min over hand vertices; reported per gait (speed bins) and per surface.
import gzip, json, math, os, sys
D = 'C:/Users/berat/Documents/Unreal Projects/sphirus_UE59/Saved/UE59Work/ref13/skin/'; R = 'C:/Users/berat/Documents/Unreal Projects/sphirus_UE59/Saved/Codex/Grip_20261106/rec/'
def norms(P, T):
    N = [[0.0, 0.0, 0.0] for _ in P]
    for a, b, c in T:
        pa, pb, pc = P[a], P[b], P[c]; u = [pb[k] - pa[k] for k in range(3)]; v = [pc[k] - pa[k] for k in range(3)]
        n = [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]]
        for i in (a, b, c):
            N[i][0] += n[0]; N[i][1] += n[1]; N[i][2] += n[2]
    for n in N:
        l = math.sqrt(n[0] ** 2 + n[1] ** 2 + n[2] ** 2) or 1.0; n[0] /= l; n[1] /= l; n[2] /= l
    return N
def gait(sp): return 'idle' if sp < 5 else 'walk' if sp < 220 else 'jog' if sp < 420 else 'sprint'
for lab in sys.argv[1:]:
    I = json.load(gzip.open(D + lab + '/idx.json.gz', 'rt')); rows = {r['f']: r for r in json.load(open(R + lab + '.json'))['rows']}
    BH = I['Manny']['bind_hand']; side = ['l' if p[0] > 0 else 'r' for p in BH]
    res = {}; worst = []
    for fn in sorted(os.listdir(D + lab)):
        if not fn.startswith('f'): continue
        S = json.load(gzip.open(D + lab + '/' + fn, 'rt')); r = rows.get(S['f'])
        if r is None: continue
        sp = math.hypot(r['vx'], r['vy']); g = gait(sp); H = S['Manny']['hand']; best = {}
        for nm in ('Manny', 'Shorts', 'Henley'):
            if nm not in S: continue
            P = S[nm]['body']; N = norms(P, I[nm]['tri']); G = {}
            cx_ = [sum(p[k] for p in P) / len(P) for k in range(3)]
            if sum((p[0] - cx_[0]) * n[0] + (p[1] - cx_[1]) * n[1] for p, n in zip(P, N)) < 0: N = [[-a for a in n] for n in N]
            for i, p in enumerate(P): G.setdefault((int(p[0] // 3), int(p[1] // 3), int(p[2] // 3)), []).append(i)
            for hi, h in enumerate(H):
                cx, cy, cz = int(h[0] // 3), int(h[1] // 3), int(h[2] // 3); bd = 64.0; bi = -1
                for dx in (-1, 0, 1):
                    for dy in (-1, 0, 1):
                        for dz in (-1, 0, 1):
                            for i in G.get((cx + dx, cy + dy, cz + dz), ()):
                                q = P[i]; d2 = (h[0] - q[0]) ** 2 + (h[1] - q[1]) ** 2 + (h[2] - q[2]) ** 2
                                if d2 < bd: bd = d2; bi = i
                if bi < 0: continue
                q = P[bi]; n = N[bi]; sd = (h[0] - q[0]) * n[0] + (h[1] - q[1]) * n[1] + (h[2] - q[2]) * n[2]
                dd = math.sqrt(bd); cl = sd if (sd < 0 and dd < 2.5 and sd < -0.6 * dd) else dd
                k = (side[hi], nm)
                if cl < best.get(k, (99,))[0]: best[k] = (cl, hi, round(q[2], 1))
        for k, v in best.items():
            res.setdefault((g, k[0], k[1]), []).append(v[0])
            if v[0] < 1.0: worst.append((round(v[0], 2), g, k, round(S['t'], 2), 'handv bind', BH[v[1]], 'surf z', v[2]))
    print('==', lab)
    for k in sorted(res):
        v = sorted(res[k]); n = len(v)
        print('  %-6s %s %-6s n%3d | min %5.2f p10 %5.2f p50 %5.2f | inside %d' % (k[0], k[1], k[2], n, v[0], v[n // 10], v[n // 2], sum(1 for x in v if x < 0)))
    for w in sorted(worst)[:8]: print('   ', w)

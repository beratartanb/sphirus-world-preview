# armcons.py <label>...: stride-to-stride arm swing consistency per gait. Cycles = right-foot forward peaks (pv mesh space, foot_r y - pelvis y);
# each cycle resampled to 20 phase bins; per side: hand (rel pelvis) cross-cycle std (cm, mean over bins), swing amplitude (fwd range) mean / CV,
# lateral range, and the CA servo output per side.
import json, math, sys
R = 'C:/Users/berat/Documents/Unreal Projects/sphirus_UE59/Saved/Codex/Grip_20261106/rec/'
def gait(sp): return 'walk' if 100 < sp < 220 else 'jog' if 300 < sp < 450 else 'sprint' if sp > 450 else None
for lab in sys.argv[1:]:
    rows = json.load(open(R + lab + '.json'))['rows']; P = []
    for r in rows:
        p = r['hook']['pv']; P.append(eval(p) if isinstance(p, str) else p)
    fy = [P[i]['foot_r'][1] - P[i]['pelvis'][1] for i in range(len(P))]
    pk = [i for i in range(2, len(P) - 2) if fy[i] == max(fy[i - 2:i + 3]) and rows[i]['t'] > 2]
    out = {}
    for a, b in zip(pk, pk[1:]):
        g = gait(math.hypot(rows[a]['vx'], rows[a]['vy']))
        if not g or g != gait(math.hypot(rows[b]['vx'], rows[b]['vy'])) or b - a < 6 or b - a > 60: continue
        for s in 'lr':
            cyc = []
            for k in range(20):
                x = a + (b - a) * k / 20.0; i0 = int(x); f = x - i0
                h = [(1 - f) * (P[i0]['hand_' + s][m] - P[i0]['pelvis'][m]) + f * (P[i0 + 1]['hand_' + s][m] - P[i0 + 1]['pelvis'][m]) for m in range(3)]
                cyc.append(h)
            ca = [abs(r['hook']['arm6'][0 if s == 'l' else 1]) for r in rows[a:b] if r['hook'].get('arm6')]
            out.setdefault((g, s), []).append((cyc, sum(ca) / max(1, len(ca))))
    print('==', lab)
    for (g, s), cs in sorted(out.items()):
        n = len(cs)
        if n < 3: continue
        sd = []
        for k in range(20):
            for m in range(3):
                v = [c[0][k][m] for c in cs]; mu = sum(v) / n; sd.append(math.sqrt(sum((x - mu) ** 2 for x in v) / n))
        amp = [max(c[0][k][1] for k in range(20)) - min(c[0][k][1] for k in range(20)) for c in cs]; am = sum(amp) / n
        lat = [max(c[0][k][0] for k in range(20)) - min(c[0][k][0] for k in range(20)) for c in cs]
        cv = math.sqrt(sum((x - am) ** 2 for x in amp) / n) / am
        print('  %-6s %s cycles %2d | cross-cycle sd %.2f cm | fwd swing %.1f cm CV %.2f | lat range %.1f | CA mean %.1f' % (g, s, n, sum(sd) / len(sd), am, cv, sum(lat) / n, sum(c[1] for c in cs) / n))

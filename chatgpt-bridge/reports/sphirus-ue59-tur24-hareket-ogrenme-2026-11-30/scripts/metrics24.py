# metrics24.py <label>...: round-24 measurement set that replaces the coarse parts of body20 / slide23 / jit23b.
#  plant slide : per foot plant (ball joint within 2 cm of its running ground height for >= 0.10 s), horizontal travel over the plant (cm) and
#                mean slide speed (cm/s), per gait band (walk / jog / sprint by capsule speed at plant start). Ground = 5th percentile foot z
#                of the recording (flat test floor) - not valid on stairs / slopes.
#  spikes      : one-frame pops of hand / foot / head relative to the pelvis = deviation of a sample from the midpoint of its neighbours,
#                normalised to a 60 Hz frame (cm); reports count > 2 / > 4 cm and the worst with its time.
#  accel       : visible minus driver component-space acceleration RMS in cm/s^2 using the real sample times (variable dt safe).
#  hip-in      : body20 box test kept but reported with depth (cm inside the 7.5 cm thigh radius / pelvis box) and span list.
import json, math, ast, sys, collections
R = 'C:/Users/berat/Documents/Unreal Projects/sphirus_UE59/Saved/Codex/Grip_20261106/rec/'
L = lambda r, k: (lambda x: ast.literal_eval(x) if isinstance(x, str) else x)(r['hook'].get(k))
def sub(a, b): return [a[i] - b[i] for i in range(3)]
def dot(a, b): return sum(a[i] * b[i] for i in range(3))
def ln(a): return math.sqrt(dot(a, a))
def seg(p, a, b):
    ab = sub(b, a); t = max(0.0, min(1.0, dot(sub(p, a), ab) / max(dot(ab, ab), 1e-6))); return ln(sub(p, [a[i] + ab[i] * t for i in range(3)]))
def band(v): return 'idle' if v < 20 else 'walk' if v < 230 else 'jog' if v < 470 else 'sprint'
for lab in sys.argv[1:]:
    rows = [r for r in json.load(open(R + lab + '.json'))['rows'] if r['hook'].get('b20')]
    B = [L(r, 'b20') for r in rows]; T = [r['t'] for r in rows]; V = [math.hypot(r['vx'], r['vy']) for r in rows]
    if len(rows) < 10 or rows[-1]['t'] - rows[0]['t'] < 1.0 or abs(rows[0]['z'] - 88) > 6:
        print('== %s INVALID (game time %.2f s, z0 %.0f: frozen PIE or wrong spawn)' % (lab, rows[-1]['t'] - rows[0]['t'] if rows else 0, rows[0]['z'] if rows else 0)); continue
    rows = [r for i, r in enumerate(rows) if i == 0 or r['t'] > rows[i - 1]['t']]; B = [L(r, 'b20') for r in rows]; T = [r['t'] for r in rows]; V = [math.hypot(r['vx'], r['vy']) for r in rows]
    out = ['== %s (%d rows, %.1f s, dt %.3f-%.3f)' % (lab, len(rows), T[-1] - T[0], min(T[i + 1] - T[i] for i in range(len(T) - 1)), max(T[i + 1] - T[i] for i in range(len(T) - 1)))]
    # plant slide
    res = collections.defaultdict(list)
    for f in ('ball_l', 'ball_r'):                       # ball joint: the ankle rolls forward ~15-20 cm in a normal stance
        zs = sorted(b[f][2] for b in B); g = zs[len(zs) // 20]
        i = 0
        while i < len(B):
            if B[i][f][2] < g + 2.0:
                j = i
                while j + 1 < len(B) and B[j + 1][f][2] < g + 2.0: j += 1
                if T[j] - T[i] >= 0.10 and V[i] >= 20:
                    d = math.hypot(B[j][f][0] - B[i][f][0], B[j][f][1] - B[i][f][1]); res[band(V[i])].append((d, d / (T[j] - T[i])))
                i = j + 1
            else: i += 1
    for k in ('walk', 'jog', 'sprint'):
        if res[k]:
            ds = sorted(x[0] for x in res[k]); ss = sorted(x[1] for x in res[k])
            out.append('  plant %-6s n%3d travel p50 %.1f p90 %.1f cm | speed p50 %.0f p90 %.0f cm/s' % (k, len(ds), ds[len(ds) // 2], ds[int(len(ds) * .9)], ss[len(ss) // 2], ss[int(len(ss) * .9)]))
    # spikes
    sp = []
    for i in range(1, len(B) - 1):
        for k in ('hand_l', 'hand_r', 'foot_l', 'foot_r', 'head'):
            a, b, c = (sub(B[j][k], B[j]['pelvis']) for j in (i - 1, i, i + 1))
            w = (T[i] - T[i - 1]) / (T[i + 1] - T[i - 1]); m = [a[q] + (c[q] - a[q]) * w for q in range(3)]
            dtn = max((T[i + 1] - T[i - 1]) * 30.0, 1.0)            # deviation scaled to a 60 Hz neighbour spacing
            sp.append((ln(sub(b, m)) / dtn, T[i], k))
    big2 = [x for x in sp if x[0] > 2.0]; big4 = [x for x in sp if x[0] > 4.0]; w = max(sp) if sp else (0, 0, '-')
    out.append('  spikes >2cm %d >4cm %d | worst %.1f cm %s at %.2f s' % (len(big2), len(big4), w[0], w[2], w[1]))
    # accel visible vs driver (cm/s^2, real dt)
    rp = [r for r in rows if r['hook'].get('pv') and r['hook'].get('pd')]
    if len(rp) > 10:
        acc = collections.defaultdict(lambda: [0.0, 0.0, 0])
        for i in range(1, len(rp) - 1):
            t0, t1, t2 = rp[i - 1]['t'], rp[i]['t'], rp[i + 1]['t']; bd = band(math.hypot(rp[i]['vx'], rp[i]['vy']))
            for k in ('foot_l', 'foot_r', 'hand_l', 'hand_r', 'head'):
                for nm, ix in (('pv', 0), ('pd', 1)):
                    p0, p1, p2 = (L(rp[j], nm)[k] for j in (i - 1, i, i + 1))
                    a = [2 * ((p2[q] - p1[q]) / (t2 - t1) - (p1[q] - p0[q]) / (t1 - t0)) / (t2 - t0) for q in range(3)]
                    acc[(bd, k)][ix] += dot(a, a)
                acc[(bd, k)][2] += 1
        for bd in ('walk', 'jog', 'sprint'):
            ks = [k for k in ('foot_l', 'foot_r', 'hand_l', 'hand_r', 'head') if acc[(bd, k)][2]]
            if ks: out.append('  accel %-6s ' % bd + ' '.join('%s %.0f/%.0f' % (k, math.sqrt(acc[(bd, k)][0] / acc[(bd, k)][2]), math.sqrt(acc[(bd, k)][1] / acc[(bd, k)][2])) for k in ks) + ' cm/s2 (visible/driver)')
    # hip-in depth
    hits = []
    for r, b in zip(rows, B):
        up = sub(b['spine_05'], b['pelvis']); u = ln(up); up = [x / u for x in up]
        rt = sub(b['clavicle_r'], b['clavicle_l']); n = ln(rt); rt = [x / n for x in rt]
        y = math.radians(r['yaw']); fw = [math.cos(y), math.sin(y), 0.0]; deep = 0.0
        for s in ('_l', '_r'):
            for p in (b['hand' + s], [(b['hand' + s][i] + b['lowerarm' + s][i]) / 2 for i in range(3)]):
                d = min(seg(p, b['thigh_l'], b['calf_l']), seg(p, b['thigh_r'], b['calf_r'])); rel = sub(p, b['pelvis'])
                lat, upd, fwd = abs(dot(rel, rt)), dot(rel, up), abs(dot(rel, fw))
                if d < 7.5: deep = max(deep, 7.5 - d)
                if lat < 13 and -6 < upd < 14 and fwd < 9: deep = max(deep, min(13 - lat, 9 - fwd))
        if deep > 0: hits.append((r['t'], deep))
    if hits:
        dp = sorted(x[1] for x in hits)
        out.append('  hip-in %.1f %% frames | depth p50 %.1f max %.1f cm | first at %s' % (100.0 * len(hits) / len(rows), dp[len(dp) // 2], dp[-1], ' '.join('%.2f' % x[0] for x in hits[:6])))
    else: out.append('  hip-in 0 frames')
    print('\n'.join(out))

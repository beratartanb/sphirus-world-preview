# cmet17.py <label>...: round-17 character metrics from hk_bones15 (visible bone world positions 'bw') + row kinematics.
# Per label: foot slide while planted (foot within 6 cm of its lowest height over a 1 s window and vertical speed < 15 cm/s): world
# horizontal foot speed in cm per frame -> p50/p95/max per gait band; stops (input release -> speed < 5 cm/s): time, distance, slide;
# turns (actor yaw rate > 60 deg/s episodes): entry speed, min speed, speed loss %; trunk pitch (pelvis -> spine_03) and head-less
# trunk lean; pelvis height above the lower foot; visible-vs-capsule horizontal offset (pelvis xy minus actor xy).
import json, math, sys
R = 'C:/Users/berat/Documents/Unreal Projects/sphirus_UE59/Saved/Codex/Grip_20261106/rec/'
def gait(sp): return 'idle' if sp < 8 else 'walk' if sp < 220 else 'jog' if sp < 450 else 'sprint'
def pct(v, q):
    v = sorted(v); return v[min(len(v) - 1, int(q * len(v)))] if v else float('nan')
for lab in [a for a in sys.argv[1:] if not a.startswith('--') and ',' not in a]:
    rows = [r for r in json.load(open(R + lab + '.json'))['rows'] if r['hook'].get('bw')]
    n = len(rows); dt = [rows[i + 1]['t'] - rows[i]['t'] for i in range(n - 1)]; fdt = sorted(dt)[len(dt) // 2] if dt else 1 / 30
    sp = [math.hypot(r['vx'], r['vy']) for r in rows]
    slide = {}
    for f in ('foot_l', 'foot_r'):
        z = [r['hook']['bw'][f][2] for r in rows]
        low = [False] * n
        for i in range(1, n - 1):
            lo = min(z[max(0, i - 15):i + 16])
            low[i] = z[i] - lo < 2.5 and abs(z[i + 1] - z[i - 1]) / (2 * fdt) < 10 and rows[i]['hook'].get('md', ['MOVE_WALKING'])[0].startswith('MOVE_WALK')
        for i in range(2, n - 2):
            if low[i] and low[i - 1] and low[i + 1]:   # planted = low for 3+ consecutive frames
                a, b = rows[i]['hook']['bw'][f], rows[i + 1]['hook']['bw'][f]
                slide.setdefault(gait(sp[i]), []).append(math.hypot(b[0] - a[0], b[1] - a[1]))
    print('==', lab, 'frames', n, 'dt %.3f' % fdt)
    for g in ('idle', 'walk', 'jog', 'sprint'):
        v = slide.get(g, [])
        if v: print('  planted-foot slide %-6s n%4d  p50 %.2f  p95 %.2f  max %.2f cm/frame' % (g, len(v), pct(v, .5), pct(v, .95), max(v)))
    rel = [float(x) for x in (sys.argv[sys.argv.index('--rel') + 1].split(',') if '--rel' in sys.argv else [])]
    for tr in rel:
        i0 = min(range(n), key=lambda k: abs(rows[k]['t'] - tr)); k = i0
        while k < n and sp[k] >= 5: k += 1
        if k < n: print('  release t %.2f from %3.0f cm/s: stop %.2f s, %.0f cm' % (tr, sp[i0], rows[k]['t'] - rows[i0]['t'], math.hypot(rows[k]['x'] - rows[i0]['x'], rows[k]['y'] - rows[i0]['y'])))
    # stops: speed falls below 5 after being > 80
    i = 1
    while i < n:
        if sp[i - 1] > 80 and any(sp[j] < 5 for j in range(i, min(n, i + 120))):
            j0 = i
            while j0 > 1 and sp[j0 - 1] >= sp[j0] - 1 and sp[j0 - 1] > 0: j0 -= 1
            peak = max(sp[max(0, i - 30):i]);
            k = i
            while k < n and sp[k] >= 5: k += 1
            if k < n and peak > 80 and (k - i) < 120:
                st = k
                while st > 0 and sp[st - 1] < peak * 0.97: st -= 1
                d = math.hypot(rows[k]['x'] - rows[st]['x'], rows[k]['y'] - rows[st]['y'])
                print('  stop from %3.0f cm/s: %.2f s, %.0f cm (t %.2f -> %.2f)' % (peak, rows[k]['t'] - rows[st]['t'], d, rows[st]['t'], rows[k]['t']))
                i = k + 30; continue
        i += 1
    # turns
    yaw = [r['yaw'] for r in rows]
    rate = [abs(((yaw[i + 1] - yaw[i] + 180) % 360) - 180) / fdt for i in range(n - 1)] + [0]
    i = 0
    while i < n:
        if rate[i] > 60:
            j = i
            while j < n and (rate[j] > 20 or any(rate[k] > 60 for k in range(j, min(n, j + 4)))): j += 1
            tot = sum(rate[k] * fdt for k in range(i, j)); e = sp[max(0, i - 3)]; m = min(sp[i:j + 1]) if j > i else e
            if tot > 30 and e > 40:
                print('  turn %4.0f deg at %3.0f cm/s: min speed %3.0f (loss %2.0f%%), %.2f s (t %.2f)' % (tot, e, m, 100 * (1 - m / max(e, 1)), (j - i) * fdt, rows[i]['t']))
            i = j + 1
        else: i += 1
    # posture
    for g in ('idle', 'walk', 'jog', 'sprint'):
        idx = [i for i in range(n) if gait(sp[i]) == g]
        if len(idx) < 10: continue
        tp, off, ph = [], [], []
        for i in idx:
            bw = rows[i]['hook']['bw']; p, s3 = bw['pelvis'], bw['spine_03']
            y = math.radians(rows[i]['yaw']); fw = (math.cos(y), math.sin(y))
            d = [s3[k] - p[k] for k in range(3)]; tp.append(math.degrees(math.atan2(d[0] * fw[0] + d[1] * fw[1], d[2])))
            off.append(math.hypot(p[0] - rows[i]['x'], p[1] - rows[i]['y']))
            ph.append(p[2] - min(bw['foot_l'][2], bw['foot_r'][2]))
        print('  %-6s trunk pitch fwd p50 %.1f p95 %.1f deg | pelvis-capsule xy offset p50 %.1f p95 %.1f cm | pelvis over lower foot p50 %.1f cm' % (g, pct(tp, .5), pct(tp, .95), pct(off, .5), pct(off, .95), pct(ph, .5)))

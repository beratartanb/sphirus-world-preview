# slide23.py <label>...: steady walk (speed band) - visible stance-foot slide (world horizontal foot speed while the foot is within 2.5 cm of
# its lowest height), step length (distance between consecutive opposite-foot plants), cadence, capsule speed.
import json, math, ast, sys
R = 'C:/Users/berat/Documents/Unreal Projects/sphirus_UE59/Saved/Codex/Grip_20261106/rec/'
for lab in sys.argv[1:]:
    rows = [r for r in json.load(open(R + lab + '.json'))['rows'] if r['hook'].get('b20')]
    B = []
    for r in rows:
        b = r['hook']['b20']; b = ast.literal_eval(b) if isinstance(b, str) else b; B.append((r, b))
    for lo, hi, name in ((60, 230, 'walk'),):
        seg = [(r, b) for r, b in B if lo < math.hypot(r['vx'], r['vy']) < hi][20:-10]
        if len(seg) < 40: print(lab, name, 'too few', len(seg)); continue
        sl = []; plants = []
        for f in ('foot_l', 'foot_r'):
            zmin = min(b[f][2] for r, b in seg)
            for k in range(1, len(seg)):
                (r0, b0), (r1, b1) = seg[k - 1], seg[k]; dt = r1['t'] - r0['t']
                if dt <= 0 or dt > 0.06: continue
                if b1[f][2] < zmin + 2.5 and b0[f][2] < zmin + 2.5: sl.append(math.hypot(b1[f][0] - b0[f][0], b1[f][1] - b0[f][1]) / dt)
                if b1[f][2] < zmin + 2.5 and b0[f][2] >= zmin + 2.5: plants.append((r1['t'], f, b1[f]))
        plants.sort(); steps = [math.hypot(plants[i][2][0] - plants[i - 1][2][0], plants[i][2][1] - plants[i - 1][2][1]) for i in range(1, len(plants)) if plants[i][1] != plants[i - 1][1]]
        dts = [plants[i][0] - plants[i - 1][0] for i in range(1, len(plants)) if plants[i][1] != plants[i - 1][1]]
        sl.sort(); v = sum(math.hypot(r['vx'], r['vy']) for r, b in seg) / len(seg)
        print('%-16s %s v %.0f | stance slide p50 %.0f p90 %.0f cm/s | step %.0f cm | cadence %.0f /min (%d steps)' % (lab, name, v, sl[len(sl) // 2], sl[int(len(sl) * 0.9)], sum(steps) / max(len(steps), 1), 60 / (sum(dts) / max(len(dts), 1)) if dts else 0, len(steps)))

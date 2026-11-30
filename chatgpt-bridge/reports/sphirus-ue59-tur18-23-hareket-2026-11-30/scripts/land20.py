# land20.py <label>...: trunk pitch (visible pelvis->spine_05, + = forward) and pelvis height timeline around the landing, max pitch rate.
import json, math, ast, sys
for lab in sys.argv[1:]:
    rows = json.load(open('C:/Users/berat/Documents/Unreal Projects/sphirus_UE59/Saved/Codex/Grip_20261106/rec/%s.json' % lab))['rows']
    land = None
    for i in range(1, len(rows)):
        if rows[i - 1]['vz'] < -150 and abs(rows[i]['vz']) < 1: land = rows[i]['t']; vimp = rows[i - 1]['vz']; break
    if land is None: print(lab, 'no landing'); continue
    seq = []
    for r in rows:
        if land - 0.15 < r['t'] < land + 1.6:
            b = r['hook']['b20']; b = ast.literal_eval(b) if isinstance(b, str) else b
            y = math.radians(r['yaw']); d = [b['spine_05'][k] - b['pelvis'][k] for k in range(3)]
            seq.append((r['t'] - land, math.degrees(math.atan2(d[0] * math.cos(y) + d[1] * math.sin(y), d[2])), b['pelvis'][2] - r['z'], math.hypot(r['vx'], r['vy']), str(r.get('mont'))[:14]))
    rate = max(abs(seq[i + 1][1] - seq[i][1]) / max(seq[i + 1][0] - seq[i][0], 1e-3) for i in range(len(seq) - 1))
    print('== %s impact vz %.0f max pitch rate %.0f deg/s' % (lab, vimp, rate))
    print('   ' + ' '.join('%.2f:%.0f/%.0f' % (a, p, h) for a, p, h, v, m in seq[::3]))
    print('   mont ' + ' '.join(sorted(set(m for *_, m in seq))))

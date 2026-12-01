# a_sway.py <label>: pelvis lateral sway (peak-to-peak, cm, actor frame) and pelvis roll proxy (hip line tilt, deg) per gait for driver and visible
import sys, math; sys.path.insert(0, r'C:\Users\berat\Documents\Unreal Projects\sphirus_UE59\Tools\Anatomy_20261201'); from an import *
R = rec(sys.argv[1]); G = {}
for r in R:
    sp = math.hypot(r['v'][0], r['v'][1])
    if r['mode'] != 'MOVE_WALKING' or r['cr'] or r['mont']: continue
    g = 'walk' if 120 < sp < 260 else ('run' if 330 < sp < 480 else ('sprint' if sp >= 520 else None))
    if not g: continue
    y = math.radians(r['yaw']); rt = (-math.sin(y), math.cos(y)); row = []
    for tag in ('D', 'V'):
        p = r[tag]['pelvis']; lat = (p[0] - r['c'][0]) * rt[0] + (p[1] - r['c'][1]) * rt[1]
        tl, tr = r[tag]['thigh_l'], r[tag]['thigh_r']; roll = math.degrees(math.atan2(tl[2] - tr[2], math.hypot(tl[0] - tr[0], tl[1] - tr[1])))
        row += [lat, roll, p[2] - (r['c'][2] - r['hh'])]
    G.setdefault(g, []).append((row, str(r.get('a', {}).get('CurrentSelectedDatabase', ''))))
for g, v in G.items():
    c = lambda i: [x[0][i] for x in v]; pp = lambda i: max(c(i)) - min(c(i)); dbs = {}
    for x in v: dbs[x[1]] = dbs.get(x[1], 0) + 1
    print('%-6s n %3d | lateral p-p D %4.1f V %4.1f | hip tilt p-p D %4.1f V %4.1f | pelvis bob p-p D %4.1f V %4.1f | %s' % (g, len(v), pp(0), pp(3), pp(1), pp(4), pp(2), pp(5), {k.replace('PSD_', ''): n for k, n in dbs.items()}))

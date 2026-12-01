# a_trunk.py <label> [every]: trunk pitch (pelvis->spine_05) and neck/head pitch (spine_05->head) of DRIVER vs VISIBLE in the actor frame (deg, + = forward)
import sys, math; sys.path.insert(0, r'C:\Users\berat\Documents\Unreal Projects\sphirus_UE59\Tools\Anatomy_20261201'); from an import *
R = rec(sys.argv[1]); ev = int(sys.argv[2]) if len(sys.argv) > 2 else 4; t0 = R[0]['t']
def pitch(r, tag, a, b):
    v = sub(r[tag][b], r[tag][a]); y = math.radians(r['yaw']); f = v[0] * math.cos(y) + v[1] * math.sin(y); return math.degrees(math.atan2(f, v[2]))
S = {'D': [], 'V': []}
for i, r in enumerate(R):
    d = (pitch(r, 'D', 'pelvis', 'spine_05'), pitch(r, 'D', 'spine_05', 'head')); v = (pitch(r, 'V', 'pelvis', 'spine_05'), pitch(r, 'V', 'spine_05', 'head'))
    S['D'].append(d); S['V'].append(v)
    if i % ev == 0: print('%5.2f %s v%4.0f trunk D %5.1f V %5.1f (%+5.1f) | head D %5.1f V %5.1f (%+5.1f) %s' % (r['t'] - t0, r['mode'][5:9], math.hypot(r['v'][0], r['v'][1]), d[0], v[0], v[0] - d[0], d[1], v[1], v[1] - d[1], r.get('p', '')))
n = len(R); print('MEAN trunk D %.1f V %.1f | head D %.1f V %.1f | max |V-D| trunk %.1f head %.1f' % (sum(x[0] for x in S['D']) / n, sum(x[0] for x in S['V']) / n, sum(x[1] for x in S['D']) / n, sum(x[1] for x in S['V']) / n, max(abs(a[0] - b[0]) for a, b in zip(S['D'], S['V'])), max(abs(a[1] - b[1]) for a, b in zip(S['D'], S['V']))))

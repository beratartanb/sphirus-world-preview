# a_cam.py <label> [every]: camera vs pawn per state: distance behind / right / up of the capsule centre (camera yaw frame), FOV, director variables,
# and the continuity gates of Docs/Camera/organic-camera-director.md section 5: largest per-frame camera move relative to the pawn (cm) and rotation step (deg).
import sys, math; sys.path.insert(0, r'C:\Users\berat\Documents\Unreal Projects\sphirus_UE59\Tools\Anatomy_20261201'); from an import *
R = [r for r in rec(sys.argv[1]) if 'cam' in r]; ev = int(sys.argv[2]) if len(sys.argv) > 2 else 0; t0 = R[0]['t']
def state(r):
    sp = math.hypot(r['v'][0], r['v'][1])
    if r['mont']: return 'trav:' + r['mont'][5:22]
    if r['mode'] == 'MOVE_FALLING': return 'air'
    if r['mode'] == 'MOVE_FLYING': return 'flying'
    if r['cr']: return 'crouch'
    return 'idle' if sp < 15 else ('walk' if sp < 260 else ('run' if sp < 500 else 'sprint'))
def rel(r):
    c = r['cam']; y = math.radians(c[4]); d = sub(c[:3], r['c']); return [-(d[0] * math.cos(y) + d[1] * math.sin(y)), -d[0] * math.sin(y) + d[1] * math.cos(y), d[2]]
G = {}; prev = None; worst = (0, 0, ''); wrot = (0, 0, '')
for i, r in enumerate(R):
    s = state(r); q = rel(r); g = G.setdefault(s, []); g.append(q + [r['cam'][6]])
    if prev is not None:
        dt = max(1e-3, r['t'] - prev['t']); pq = rel(prev); jump = dist(q, pq); rot = abs(((r['cam'][4] - prev['cam'][4] + 180) % 360) - 180) + abs(r['cam'][3] - prev['cam'][3])
        if jump > worst[0]: worst = (jump, r['t'] - t0, s)
        if rot > wrot[0]: wrot = (rot, r['t'] - t0, s)
    if ev and i % ev == 0: print('%6.2f %-22s back %6.1f right %5.1f up %5.1f fov %4.1f %s' % (r['t'] - t0, s, q[0], q[1], q[2], r['cam'][6], {k: (round(v, 1) if isinstance(v, float) else v) for k, v in r.get('cv', {}).items()}))
    prev = r
print('state                    n   back mean (min..max)      right mean   up mean (min..max)    fov')
for s, g in G.items():
    c = lambda k: [x[k] for x in g]; m = lambda k: sum(c(k)) / len(g)
    print('%-22s %4d  %6.1f (%5.1f..%5.1f)   %6.1f     %6.1f (%5.1f..%5.1f)  %5.1f' % (s, len(g), m(0), min(c(0)), max(c(0)), m(1), m(2), min(c(2)), max(c(2)), m(3)))
print('largest camera step relative to the pawn in one frame: %.1f cm at t=%.2f (%s) | largest rotation step: %.2f deg at t=%.2f (%s)' % (worst + wrot))

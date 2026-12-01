# lab_sim.py: simulate every chain zone from the clip samples + zone_data (join fixes): capsule path, body low point, hand / foot extremes.
# Output anat/lab_sim.json: zone -> dx, dy, dz (capsule end, zone frame: x fwd, y right, z up), zmin (lowest body point), yaw, hand/foot envelopes.
import sys, json, math; sys.path.insert(0, r'C:\Users\berat\Documents\Unreal Projects\sphirus_UE59\Tools\Anatomy_20261201'); sys.path.insert(0, r'C:\Users\berat\Documents\Unreal Projects\sphirus_UE59\Tools\AssetIntake_20261130')
from an import *; import zone_spec as Z
D = json.load(open(W + r'\zone_data.json'))
def cn(x): return (x[0] if isinstance(x, (tuple, list)) else x).split('/')[-1]
def mont(c): return 'AM_Z_' + c.split('_', 1)[1]
def act(v): return [v[1], -v[0], v[2]]
def rz(v, a): c, s = math.cos(a), math.sin(a); return [v[0] * c - v[1] * s, v[0] * s + v[1] * c, v[2]]
def yaw_of(q): return math.atan2(2 * (q[3] * q[2] + q[0] * q[1]), 1 - 2 * (q[1] * q[1] + q[2] * q[2]))
def sim(seq, end=True):
    p = [0.0, 0.0, 0.0]; psi = 0.0; prev = None; low = 0.0; hands = []; feet = []; path = []
    f = D['fix'].get('None>' + mont(seq[0]))
    if f: p = [p[k] + f[k] for k in range(3)]
    for c in seq:
        C = clip(c)
        if prev:
            f = D['fix'].get(mont(prev) + '>' + mont(c))
            if f: p = [p[k] + rz(f, psi)[k] for k in range(3)]
        r0 = C['rows'][0]['root']; y0 = yaw_of(r0[3:])
        for r in C['rows']:
            d = act(qrot(qinv(r0[3:]), sub(r['root'][:3], r0[:3]))); pt = [p[k] + rz(d, psi)[k] for k in range(3)]; pst = psi - (yaw_of(r['root'][3:]) - y0) * 0 + 0
            pst = psi + (yaw_of(r['root'][3:]) - y0)
            def wb(b):
                v = act(qrot(qinv(r['root'][3:]), sub(r[b][:3], r['root'][:3]))); w = rz(v, pst); return [pt[k] + w[k] for k in range(3)]
            fl, fr, hl, hr, pe = wb('foot_l'), wb('foot_r'), wb('hand_l'), wb('hand_r'), wb('pelvis')
            low = min(low, min(fl[2], fr[2]) - 9.0, min(hl[2], hr[2]) - 4.0, pe[2] - 14.0); hands.append((hl, hr)); feet.append((fl, fr)); path.append(pt)
        rl = C['rows'][-1]['root']; d = act(qrot(qinv(r0[3:]), sub(rl[:3], r0[:3]))); p = [p[k] + rz(d, psi)[k] for k in range(3)]; psi += yaw_of(rl[3:]) - y0; prev = c
    f = D['fix'].get(mont(prev) + '>END')
    if f and end: p = [p[k] + rz(f, psi)[k] for k in range(3)]
    hz = [min(h[0][2], h[1][2]) for h in hands]; hx = [max(h[0][0], h[1][0]) for h in hands]
    hm = lambda h: [(h[0][k] + h[1][k]) / 2 for k in range(3)]
    return dict(hand_end=hm(hands[-1]), hand_l_end=hands[-1][0], hand_r_end=hands[-1][1], foot_end=[feet[-1][0], feet[-1][1]], pel_end=path[-1], dx=p[0], dy=p[1], dz=p[2], zmin=low, yaw=math.degrees(psi), hand_zmax=max(max(h[0][2], h[1][2]) for h in hands), hand_xmax=max(hx), foot_zmax=max(max(f[0][2], f[1][2]) for f in feet), path_zmax=max(q[2] for q in path), path_zmin=min(q[2] for q in path))
out = {}
for zn, z in Z.Z.items():
    seq = [cn(c) for c, n in z[1] for _ in range(n)]
    if all(clip(c) for c in seq): out[zn] = sim(seq)
    else: print('MISSING', zn)
G = {}
for zn, g in Z.GRID.items():
    st = [cn(x) for x in g['steps']]; idle = cn(g['idle'])
    a = sim(st + [idle], end=False); o = {'idle_hand': a['hand_end'], 'idle_hl': a['hand_l_end'], 'idle_hr': a['hand_r_end'], 'idle_feet': a['foot_end'], 'idle_cap': [a['dx'], a['dy'], a['dz']], 'zmin': a['zmin']}
    up = [cn(x) for x in g['up']]; ymax = g['ymax']; ups = [up[i % len(up)] for i in range(ymax)] if up else []
    if g['top']:
        t = sim(st + [idle] + ups + [cn(x) for x in g['top']]); o['top_end'] = [t['dx'], t['dy'], t['dz']]; o['top_handzmax'] = t['hand_zmax']
    if ups:
        h = sim(st + [idle] + ups, end=False); o['high_hand'] = h['hand_end']
    for k in ('left', 'right'):
        if g[k]:
            n = abs(g['xmin'] if k == 'left' else g['xmax']); h = sim(st + [idle] + [cn(g[k][i % len(g[k])]) for i in range(n)], end=False); o[k + '_hand'] = h['hand_end']
    if g['bottom']:
        t = sim(st + [idle] + [cn(x) for x in g['bottom']]); o['bottom_end'] = [t['dx'], t['dy'], t['dz']]
    G[zn] = o
    print(zn, {k: ([round(x) for x in v] if isinstance(v, list) and not isinstance(v[0], list) else (round(v) if isinstance(v, float) else '..')) for k, v in o.items()})
out['__grid__'] = G
json.dump(out, open(W + r'\lab_sim.json', 'w'))
T = json.load(open(W + r'\lab_test2.json'))
print('zone                 sim end (x,y,z) zmin yaw | measured end (x,y,z over the zone actor)')
for zn, s in out.items():
    if zn.startswith('__'): continue
    t = T.get(zn)
    if t and (abs(s['dz'] - t[6] - 0) > 12 or s['zmin'] < -20 or abs(s['yaw']) > 20): print('%-20s %5.0f %5.0f %5.0f  zmin %5.0f yaw %4.0f | %5d %5d %5d %s' % (zn, s['dx'], s['dy'], s['dz'], s['zmin'], s['yaw'], t[4], t[5], t[6], t[7]))

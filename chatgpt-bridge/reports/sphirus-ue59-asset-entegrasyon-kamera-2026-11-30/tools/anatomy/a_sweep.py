# a_sweep.py <TAG> [zone ...]: offline contact audit of sweep_zone.txt recordings (rec/<TAG>_<zone>.json + anat/props.json).
# Per zone: deepest SIGNED distance (cm, < 0 = inside a prop) of visible (V) and driver (D) bones per group, while a zone montage plays; the montage
# and recording row of the worst visible frame; hand / foot pin error (a_pin) and limb self-overlap (a_self). Floor props are skipped for the feet
# contact groups only when the label starts with 'Floor'. Output: table + anat/sweep_<TAG>.json.
import sys, json, math, os, glob
sys.path.insert(0, r'C:\Users\berat\Documents\Unreal Projects\sphirus_UE59\Tools\Anatomy_20261201')
import an, a_self, a_pin
W = an.W; PJ = json.load(open(os.path.join(W, 'props.json'))); PROPS = PJ['props']
GROUPS = {'hand': ('hand_l', 'hand_r'), 'knee': ('calf_l', 'calf_r'), 'foot': ('ball_l', 'ball_r', 'foot_l', 'foot_r'), 'trunk': ('pelvis', 'spine_05'), 'head': ('head',), 'elbow': ('lowerarm_l', 'lowerarm_r')}
def qinv_rot(q, v):   # rotate v by the inverse of quaternion q (x, y, z, w)
    x, y, z, w = -q[0], -q[1], -q[2], q[3]
    tx = 2 * (y * v[2] - z * v[1]); ty = 2 * (z * v[0] - x * v[2]); tz = 2 * (x * v[1] - y * v[0])
    return [v[0] + w * tx + (y * tz - z * ty), v[1] + w * ty + (z * tx - x * tz), v[2] + w * tz + (x * ty - y * tx)]
def sdf(P, pr):
    l = qinv_rot(pr['q'], [P[i] - pr['p'][i] for i in range(3)]); s = pr['s']; l = [l[i] / s[i] - pr['c'][i] for i in range(3)]; h = pr['h']
    if pr['cyl']: d = ((math.hypot(l[0], l[1]) - h[0]) * s[0], (abs(l[2]) - h[2]) * s[2])
    else: d = tuple((abs(l[i]) - h[i]) * s[i] for i in range(3))
    o = math.sqrt(sum(max(x, 0.0) ** 2 for x in d)); return o if o > 0 else max(d)
def near_props(c):
    out = []
    for pr in PROPS:
        if pr['n'].startswith('Floor') or 'Label' in pr['n']: continue
        r = max(pr['h'][i] * pr['s'][i] for i in range(3)) * 1.8 + 450
        if abs(pr['p'][0] - c[0]) < r and abs(pr['p'][1] - c[1]) < r and abs(pr['p'][2] - c[2]) < r + 300: out.append(pr)
    return out
def zone(tag, zn):
    rows = an.rec(tag + '_' + zn); mr = [(i, r) for i, r in enumerate(rows) if r.get('mont')]
    if not mr: return None
    pp = near_props(mr[0][1]['c']); res = {'n': len(mr), 'props': len(pp)}
    for g, bs in GROUPS.items():
        best = {'V': (99.0, None), 'D': (99.0, None)}
        for i, r in mr:
            for t in ('V', 'D'):
                for b in bs:
                    if b not in r[t]: continue
                    for pr in pp:
                        d = sdf(r[t][b], pr)
                        if d < best[t][0]: best[t] = (d, (i, str(r['mont']).replace('AM_Z_', ''), b, pr['n']))
        res[g] = {'V': round(best['V'][0], 1), 'D': round(best['D'][0], 1), 'at': best['V'][1]}
    n, pin = a_pin.run(tag + '_' + zn); res['pin'] = pin
    so = a_self.run(tag + '_' + zn, 3.0, True) if 'run' in dir(a_self) else []
    res['self'] = [(k, p, round(dm, 1), round(vm, 1), round(vf * 100)) for (k, p, nn, dm, df, vm, vf) in (so or [])[:3]]
    return res
if __name__ == '__main__':
    tag = sys.argv[1]; zs = sys.argv[2:] or sorted(os.path.basename(f)[len(tag) + 1:-5] for f in glob.glob(os.path.join(W, 'rec', tag + '_*.json')))
    out = {}; print('%-34s %4s | %s | pin hand p95/max foot p95/max | worst self V (D)' % ('zone', 'n', '  '.join('%-11s' % (g + ' V/D') for g in GROUPS)))
    for zn in zs:
        try: r = zone(tag, zn)
        except Exception as e: print(zn, 'ERR', e); continue
        if not r: print(zn, 'no montage rows'); continue
        out[zn] = r; s = r['self'][0] if r['self'] else None
        print('%-34s %4d | %s | %5.1f %5.1f  %5.1f %5.1f | %s' % (zn[:34], r['n'], '  '.join('%5.1f/%5.1f' % (r[g]['V'], r[g]['D']) for g in GROUPS), r['pin']['hand'][1], r['pin']['hand'][2], r['pin']['foot'][1], r['pin']['foot'][2], ('%s %.1f (%.1f) %d%%' % (s[1], s[3], s[2], s[4])) if s else '-'))
    json.dump(out, open(os.path.join(W, 'sweep_%s.json' % tag), 'w'))

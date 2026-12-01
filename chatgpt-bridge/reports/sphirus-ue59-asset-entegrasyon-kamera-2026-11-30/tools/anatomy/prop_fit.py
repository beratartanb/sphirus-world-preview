# prop_fit.py <TAG> [zone ...]: fit the chain-zone lab boxes to the DRIVER body of the sweep recordings (rec/<TAG>_<zone>.json, anat/props.json).
# The chain props (Pad_ / Top_ / Obs_ of lab_refit.py) are stage blocks sized from root travel; the body hung / vaulted THROUGH them.
# 1. CARVE: body spheres (bone + radius) of every montage frame must be outside every box. The deepest sphere picks the face (top or a side)
#    that frees it with the smallest move, unless that move takes the surface away from a planted foot; repeat. Thin props (bars, rails, rungs,
#    cables: smallest size < 12 cm) and cylinders are not carved.
# 2. LIP: a hand that stays planted (< 12 cm/s for >= 8 frames) with its fingers pointing forward and no surface within 4.5 cm gets a 5 cm lip
#    under the fingers (pack clips grip lips below the walk surface).
# Output: Tools/Anatomy_20261201/prop_fit.json {zone: {'boxes': {label: [cx, cy, cz, sx, sy, sz]}, 'lips': [[label, cx, cy, cz, sx, sy, sz]], 'log': [...]}}
import sys, json, math, os, glob
sys.path.insert(0, r'C:\Users\berat\Documents\Unreal Projects\sphirus_UE59\Tools\Anatomy_20261201')
import an
W = an.W; PJ = json.load(open(os.path.join(W, 'props.json'))); OUTP = r'C:\Users\berat\Documents\Unreal Projects\sphirus_UE59\Tools\Anatomy_20261201\prop_fit.json'
SPH = [('pelvis', None, 11.0), ('spine_03', None, 11.0), ('spine_05', None, 12.0), ('head', None, 9.0), ('thigh_l', 'calf_l', 7.0), ('thigh_r', 'calf_r', 7.0), ('calf_l', None, 4.0), ('calf_r', None, 4.0),
       ('calf_l', 'foot_l', 4.5), ('calf_r', 'foot_r', 4.5), ('foot_l', None, 4.0), ('foot_r', None, 4.0), ('ball_l', None, 2.5), ('ball_r', None, 2.5), ('lowerarm_l', None, 4.0), ('lowerarm_r', None, 4.0),
       ('lowerarm_l', 'hand_l', 3.5), ('lowerarm_r', 'hand_r', 3.5), ('hand_l', None, 2.5), ('hand_r', None, 2.5)]
def boxes_near(lo, hi):
    out = {}
    for p in PJ['props']:
        n = p['n']
        if 'Floor' in n or 'Label' in n or n.startswith('Grid_') or p['cyl']: continue
        if abs(p['q'][0]) > 1e-3 or abs(p['q'][1]) > 1e-3 or abs(p['q'][2]) > 1e-3: continue          # axis aligned boxes only
        c = [p['p'][i] + p['c'][i] * p['s'][i] for i in range(3)]; h = [p['h'][i] * p['s'][i] for i in range(3)]
        if all(c[i] + h[i] > lo[i] - 30 and c[i] - h[i] < hi[i] + 30 for i in range(3)): out[n] = [c[i] - h[i] for i in range(3)] + [c[i] + h[i] for i in range(3)]   # x0 y0 z0 x1 y1 z1
    return out
def pen(P, r, b):   # sphere inside the box? -> moves that free it via (+x, -x, +y, -y, top); None when outside
    if not all(b[i] - r < P[i] < b[i + 3] + r for i in range(3)): return None
    return {'x1': b[3] - (P[0] - r), 'x0': (P[0] + r) - b[0], 'y1': b[4] - (P[1] - r), 'y0': (P[1] + r) - b[1], 'z1': b[5] - (P[2] - r)}
def sd_box(P, b):
    d = [max(b[i] - P[i], P[i] - b[i + 3]) for i in range(3)]; o = math.sqrt(sum(max(x, 0.0) ** 2 for x in d)); return o if o > 0 else max(d)
def fit(tag, zn):
    rows = [r for r in an.rec(tag + '_' + zn) if r.get('mont')]
    if len(rows) < 5: return None
    pts = []; lo = [1e9] * 3; hi = [-1e9] * 3
    for k, r in enumerate(rows):
        D = r['D']
        for a, b, rad in SPH:
            if a not in D or (b and b not in D): continue
            P = D[a] if not b else [(D[a][i] + D[b][i]) / 2 for i in range(3)]; pts.append((k, a if not b else a + '+' + b, P, rad))
            for i in range(3): lo[i] = min(lo[i], P[i]); hi[i] = max(hi[i], P[i])
    B = boxes_near(lo, hi); B0 = {n: list(b) for n, b in B.items()}; log = []
    # planted feet (ball still for 6+ frames): (frame, point)
    planted = []
    for s in ('ball_l', 'ball_r'):
        run = []
        for k in range(1, len(rows)):
            if s in rows[k]['D'] and s in rows[k - 1]['D'] and an.dist(rows[k]['D'][s], rows[k - 1]['D'][s]) / max(rows[k].get('dt', 0.04), 0.01) < 12.0: run.append(k)
            else:
                if len(run) >= 6: planted += [rows[j]['D'][s] for j in run]
                run = []
        if len(run) >= 6: planted += [rows[j]['D'][s] for j in run]
    carved = False
    for n, b in B.items():
        if min(b[3] - b[0], b[4] - b[1], b[5] - b[2]) < 60.0: continue          # stage blocks only: thin obstacles are reported, not carved
        ins = [(P, rad, nm, k) for k, nm, P, rad in pts if not (nm.startswith('ball') or nm.startswith('foot') or nm.startswith('hand')) and pen(P, rad, b) and min(pen(P, rad, b).values()) > 1.5]
        if not ins: continue
        on_top = [q for q in planted if b[1] < q[1] < b[4] and -3.0 <= q[2] - b[5] < 8.0 and b[0] < q[0] < b[3]]
        x1 = min(P[0] - rad for P, rad, nm, k in ins); x0 = max(P[0] + rad for P, rad, nm, k in ins); z1 = min(P[2] - rad for P, rad, nm, k in ins) - 1.0
        opts = []
        if x1 - b[0] >= 40.0 and not any(q[0] > x1 for q in on_top): opts.append((b[3] - x1, 'x1', x1))
        if b[3] - x0 >= 40.0 and not any(q[0] < x0 for q in on_top): opts.append((x0 - b[0], 'x0', x0))
        if not on_top and b[5] - z1 <= 60.0 and z1 - b[2] >= 20.0: opts.append(((b[5] - z1) * 1.5, 'z1', z1))
        w = min(ins, key=lambda t: t[0][0] - t[1])
        if not opts: log.append('%s COMPLEX (not fitted: %d spheres inside, e.g. %s @%s)' % (n, len(ins), w[2], str(rows[w[3]]['mont']).replace('AM_Z_', '')[:26])); continue
        mv, f, val = min(opts); i = 'xyz'.index(f[0])
        if f[1] == '1': b[i + 3] = val
        else: b[i] = val
        carved = True; log.append('%s %s -%.0f' % (n, f, mv if f != 'z1' else mv / 1.5))
    # lips for planted hands without a surface
    lips = []
    for s in (('l', 'r') if carved else ()):
        run = []; h = 'hand_' + s
        def flush(run):
            if len(run) < 8: return
            r = rows[run[len(run) // 2]]['D']; m1 = r.get('middle_01_' + s); m3 = r.get('middle_03_' + s); hd = r[h]
            if not m1 or not m3: return
            u = [m3[0] - hd[0], m3[1] - hd[1]]; ul = math.hypot(u[0], u[1])
            if ul < 5.0: return                                                    # fingers vertical: flat hand on a face, no lip
            if min([min(sd_box(m1, b), sd_box(m3, b)) for b in B.values()] + [99]) < 6.0: return
            top = min(m1[2], m3[2]) - 1.2; ax = 0 if abs(u[0]) >= abs(u[1]) else 1; sg = 1.0 if u[ax] > 0 else -1.0
            a0 = m1[ax] - sg * 1.0; a1 = m3[ax] + sg * 4.0; c = [hd[0], hd[1], top - 2.5]; c[ax] = (a0 + a1) / 2; size = [34.0, 34.0, 5.0]; size[ax] = max(8.0, abs(a1 - a0))
            lips.append([c, size, str(rows[run[0]]['mont']).replace('AM_Z_', '')[:26]])
        for k in range(1, len(rows)):
            if h in rows[k]['D'] and h in rows[k - 1]['D'] and an.dist(rows[k]['D'][h], rows[k - 1]['D'][h]) / max(rows[k].get('dt', 0.04), 0.01) < 12.0: run.append(k)
            else: flush(run); run = []
        flush(run)
    # merge lips that overlap in height / depth
    merged = []
    for c, size, m in lips:
        for g in merged:
            if abs(g[0][2] - c[2]) < 6 and abs(g[0][0] - c[0]) < 25 and abs(g[0][1] - c[1]) < 90:
                for i in (0, 1):
                    a0 = min(g[0][i] - g[1][i] / 2, c[i] - size[i] / 2); a1 = max(g[0][i] + g[1][i] / 2, c[i] + size[i] / 2); g[0][i] = (a0 + a1) / 2; g[1][i] = a1 - a0
                break
        else: merged.append([list(c), list(size), m])
    out = {'boxes': {}, 'lips': [], 'log': log}
    for n, b in B.items():
        if b != B0[n]: out['boxes'][n] = [round((b[i] + b[i + 3]) / 2, 1) for i in range(3)] + [round(b[i + 3] - b[i], 1) for i in range(3)]
    for j, (c, size, m) in enumerate(merged): out['lips'].append(['Lip_%s_%d' % (zn, j)] + [round(x, 1) for x in c] + [round(x, 1) for x in size]); log.append('lip %d for %s' % (j, m))
    return out
if __name__ == '__main__':
    tag = sys.argv[1]; zs = sys.argv[2:] or sorted(os.path.basename(f)[len(tag) + 1:-5] for f in glob.glob(os.path.join(W, 'rec', tag + '_*.json')))
    Z = PJ['zones']; res = json.load(open(OUTP)) if os.path.exists(OUTP) and sys.argv[2:] else {}
    for zn in zs:
        if zn not in Z: continue
        try: r = fit(tag, zn)
        except Exception as e: print(zn, 'ERR', repr(e)); continue
        if r and (r['boxes'] or r['lips']): res[zn] = r; print('%-30s boxes %d lips %d | %s' % (zn, len(r['boxes']), len(r['lips']), '; '.join(r['log'])[:260]))
        elif zn in res: del res[zn]
    json.dump(res, open(OUTP, 'w'), indent=0); print('zones with edits', len(res))

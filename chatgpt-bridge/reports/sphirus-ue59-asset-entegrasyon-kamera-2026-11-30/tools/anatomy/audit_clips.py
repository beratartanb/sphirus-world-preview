# audit_clips.py: (1) capsule-driven clips (jump/air/land/crouch/slide DBs): baked body travel relative to the root; (2) chain joins: pose-relative-to-root jump between clips.
import sys, json; sys.path.insert(0, r'C:\Users\berat\Documents\Unreal Projects\sphirus_UE59\Tools\Anatomy_20261201'); sys.path.insert(0, r'C:\Users\berat\Documents\Unreal Projects\sphirus_UE59\Tools\AssetIntake_20261130')
from an import *; import pack_db_spec as S, zone_spec as Z
B = ('pelvis', 'hand_l', 'hand_r', 'foot_l', 'foot_r')
def rel(c, i, b):
    r = c['rows'][i]; return qrot(qinv(r['root'][3:]), sub(r[b][:3], r['root'][:3]))
out = {'db': {}, 'join': []}
print('== 1. capsule-driven DB clips: pelvis / lowest foot relative to root (cm), root travel')
for db, (_, clips, _) in S.SPEC.items():
    for p in clips:
        n = p.split('/')[-1]; c = clip(n)
        if not c: print('  MISSING', n); continue
        pz = [rel(c, i, 'pelvis')[2] for i in range(len(c['rows']))]; fz = [min(rel(c, i, 'foot_l')[2], rel(c, i, 'foot_r')[2]) for i in range(len(c['rows']))]
        py = [rel(c, i, 'pelvis')[1] for i in range(len(c['rows']))]
        rz = [r['root'][2] for r in c['rows']]; ry = [r['root'][1] for r in c['rows']]
        flag = 'BAKED-Z' if (max(fz) > 25 or min(fz) < -12) else ''
        if max(py) - min(py) > 40: flag += ' BAKED-FWD'
        out['db'][n] = dict(db=db, pel=[min(pz), max(pz)], foot=[min(fz), max(fz)], pely=[min(py), max(py)], rootz=[min(rz), max(rz)], rooty=[min(ry), max(ry)], flag=flag)
        print('  %-22s %-46s len %4.2f pelvisZ %5.0f..%5.0f lowfootZ %5.0f..%5.0f pelvisFwd %5.0f..%5.0f | rootZ %5.0f..%5.0f rootFwd %5.0f..%5.0f %s' % (db[10:], n, c['len'], min(pz), max(pz), min(fz), max(fz), min(py), max(py), min(rz), max(rz), min(ry), max(ry), flag))
print('== 2. chain joins: |pose rel. root at end of A - at start of B| (cm), worst of pelvis/hands/feet')
def cn(x): return (x[0] if isinstance(x, (tuple, list)) else x).split('/')[-1]
def join(zone, a, b, kind):
    A, Bc = clip(cn(a)), clip(cn(b))
    if not A or not Bc: print('  MISSING', zone, cn(a), cn(b)); return
    d = {x: dist(rel(A, len(A['rows']) - 1, x), rel(Bc, 0, x)) for x in B}; w = max(d.values())
    dz = rel(Bc, 0, 'pelvis')[2] - rel(A, len(A['rows']) - 1, 'pelvis')[2]
    out['join'].append(dict(zone=zone, a=cn(a), b=cn(b), kind=kind, worst=w, pelvis_dz=dz, d=d))
for zn, z in Z.Z.items():
    st = [c for c, n in z[1] for _ in range(n)]
    for i in range(len(st) - 1): join(zn, st[i], st[i + 1], 'chain')
for zn, g in Z.GRID.items():
    e = g['steps'][-1]; join(zn, e, g['idle'], 'entry>idle')
    for k in ('left', 'right', 'up', 'down'):
        for m in g[k]: join(zn, g['idle'], m, 'idle>' + k); join(zn, m, g['idle'], k + '>idle'); join(zn, m, m, k + '>' + k)
    for k in ('top', 'bottom'):
        if g[k]:
            join(zn, g['idle'], g[k][0], 'idle>' + k)
            for i in range(len(g[k]) - 1): join(zn, g[k][i], g[k][i + 1], k + ' chain')
            if g['up'] and k == 'top': join(zn, g['up'][-1], g[k][0], 'up>top')
J = sorted(out['join'], key=lambda j: -j['worst'])
bad = [j for j in J if j['worst'] > 8]
print('  joins %d, > 8 cm: %d, > 20 cm: %d' % (len(J), len(bad), len([j for j in J if j['worst'] > 20])))
for j in bad[:70]: print('  %5.1f (pelvis dz %+6.1f) %-18s %-12s %s -> %s' % (j['worst'], j['pelvis_dz'], j['zone'], j['kind'], j['a'][5:], j['b'][5:]))
json.dump(out, open(W + r'\audit_clips.json', 'w'))

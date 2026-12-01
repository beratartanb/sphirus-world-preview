# join_fit.py: for joins whose poses differ after the root fix: per-bone residual, and the best alternative join (leave A earlier / enter B later).
import sys, json, math; sys.path.insert(0, r'C:\Users\berat\Documents\Unreal Projects\sphirus_UE59\Tools\Anatomy_20261201'); from an import *
B5 = ('pelvis', 'hand_l', 'hand_r', 'foot_l', 'foot_r', 'head')
def rel(c, i, b):
    r = c['rows'][i]; return qrot(qinv(r['root'][3:]), sub(r[b][:3], r['root'][:3]))
def res(A, i, B, j, basis):
    v = [sum(rel(A, i, b)[k] - rel(B, j, b)[k] for b in basis) / len(basis) for k in range(3)]
    d = {b: dist(sub(rel(A, i, b), v), rel(B, j, b)) for b in B5}; return max(d.values()), d, v
J = [x.split('>') for x in sys.argv[1:]]
for a, b in J:
    A, B = clip(a), clip(b); na, nb = len(A['rows']), len(B['rows'])
    for basis in (('hand_l', 'hand_r'), ('pelvis',)):
        w, d, v = res(A, na - 1, B, 0, basis)
        best = min(((res(A, i, B, j, basis)[0], i, j) for i in range(max(0, int(na * 0.5)), na) for j in range(0, max(1, int(nb * 0.5)))), key=lambda x: x[0])
        print('%s > %s | basis %s: end>start worst %.0f %s | best %.0f at A %.2fs/%.2fs B %.2fs' % (a[5:], b[5:], basis[0][:4], w, {k[:1] + k[-1]: round(x) for k, x in d.items()}, best[0], best[1] / 30.0, A['len'], best[2] / 30.0))

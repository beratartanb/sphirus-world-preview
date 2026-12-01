# chain_solve.py: per-clip root re-basing so that the pose relative to the root is continuous through every zone chain / grid.
# Unknown per clip: c0 (root shift at clip start) and c1 (at clip end); constant (c0 == c1) unless the clip is a chain exit (c1 = 0: body over the capsule
# when locomotion resumes) or an entry (c0 = 0). Join A->B: c0[B] = c1[A] + (rel_B(0) - rel_A(end)).  Output anat/chain_offsets.json + conflicts.
import sys, json; sys.path.insert(0, r'C:\Users\berat\Documents\Unreal Projects\sphirus_UE59\Tools\Anatomy_20261201'); sys.path.insert(0, r'C:\Users\berat\Documents\Unreal Projects\sphirus_UE59\Tools\AssetIntake_20261130')
from an import *; import zone_spec as Z, pack_db_spec as S
def cn(x): return (x[0] if isinstance(x, (tuple, list)) else x).split('/')[-1]
def rel(c, i, b):
    r = c['rows'][i]; return qrot(qinv(r['root'][3:]), sub(r[b][:3], r['root'][:3]))
def hang(c, i): return min(rel(c, i, 'hand_l')[2], rel(c, i, 'hand_r')[2]) > rel(c, i, 'pelvis')[2] + 25
def ref(c, i, h):
    if h: a, b = rel(c, i, 'hand_l'), rel(c, i, 'hand_r'); return [(a[k] + b[k]) / 2 for k in range(3)]
    p = rel(c, i, 'pelvis'); return [p[0], p[1], min(rel(c, i, 'foot_l')[2], rel(c, i, 'foot_r')[2])]
def d(a, b):
    A, B = clip(a), clip(b); h = hang(A, -1) and hang(B, 0); return sub(ref(B, 0, h), ref(A, len(A['rows']) - 1, h))
chains = {}   # zone -> list of sequences (each a list of clip names); grid sequences built from idle
for zn, z in Z.Z.items(): chains[zn] = [[cn(c) for c, n in z[1] for _ in range(n)]]
for zn, g in Z.GRID.items():
    idle = cn(g['idle']); seqs = [[cn(x) for x in g['steps']] + [idle]]
    for k in ('left', 'right', 'up', 'down'):
        for m in g[k]: seqs.append([idle, cn(m), idle])
    for k in ('top', 'bottom'):
        if g[k]: seqs.append([idle] + [cn(x) for x in g[k]] + ['<END>'])
    chains[zn] = seqs
for zn, p in Z.PAIRED.items(): chains[zn] = [[cn(p['me'])]]
C0, C1, conf = {}, {}, []
def setc(dic, k, v, why):
    if k in dic:
        e = dist(dic[k], v)
        if e > 4.0: conf.append((k, [round(x, 1) for x in dic[k]], [round(x, 1) for x in v], why))
        return
    dic[k] = v
for zn, seqs in chains.items():
    for si, seq in enumerate(seqs):
        seq = [x for x in seq]; end_exit = seq[-1] == '<END>' or (zn in Z.Z or zn in Z.PAIRED)
        if seq[-1] == '<END>': seq = seq[:-1]
        if not all(clip(x) for x in seq): print('MISSING', zn, seq); continue
        first_entry = (si == 0)
        cur = [0.0, 0.0, 0.0] if first_entry else C0.get(seq[0])
        if cur is None: print('NO IDLE BASE', zn); continue
        for i, x in enumerate(seq):
            setc(C0, x, cur, zn + ' start')
            last = i == len(seq) - 1
            c1 = [0.0, 0.0, 0.0] if (last and end_exit) else C0[x]
            if x == seq[i - 1] and i > 0: c1 = C1.get(x, c1)
            setc(C1, x, c1, zn + ' end'); c1 = C1[x]
            if not last: cur = [c1[k] + d(x, seq[i + 1])[k] for k in range(3)]
db = {c.split('/')[-1] for v in S.SPEC.values() for c in v[1]}
out = {k: {'c0': C0[k], 'c1': C1[k]} for k in C0 if dist(C0[k], [0, 0, 0]) > 1.5 or dist(C1[k], [0, 0, 0]) > 1.5}
json.dump(out, open(W + r'\chain_offsets.json', 'w'), indent=0)
print('clips with a root re-base:', len(out), 'of', len(C0), '| also in MM DBs:', sorted(set(out) & db))
for k, v in sorted(out.items(), key=lambda kv: -dist(kv[1]['c0'], [0, 0, 0])): print('  %-52s c0 %s c1 %s' % (k, [round(x) for x in v['c0']], [round(x) for x in v['c1']]))
print('conflicts (same clip needs different bases):', len(conf))
for c in conf: print('  ', c)

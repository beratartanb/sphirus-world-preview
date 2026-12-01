# zone_data.py: join fixes + travel for BP_Sph_TravZone (runtime root re-basing; clips stay untouched).
# Fix["A>B"] = capsule shift (actor-local) that keeps the body where it is when clip B (other root convention) follows clip A.
# Trav[A]    = root travel of clip A in its start frame (actor-local): closed-loop correction of root motion lost in blends / frame steps.
import sys, json, math; sys.path.insert(0, r'C:\Users\berat\Documents\Unreal Projects\sphirus_UE59\Tools\Anatomy_20261201'); sys.path.insert(0, r'C:\Users\berat\Documents\Unreal Projects\sphirus_UE59\Tools\AssetIntake_20261130')
from an import *; import zone_spec as Z
def cn(x): return (x[0] if isinstance(x, (tuple, list)) else x).split('/')[-1]
def rel(c, i, b):
    r = c['rows'][i]; return qrot(qinv(r['root'][3:]), sub(r[b][:3], r['root'][:3]))
def hang(c, i): return min(rel(c, i, 'hand_l')[2], rel(c, i, 'hand_r')[2]) > rel(c, i, 'pelvis')[2] + 25
def ref(c, i, h):
    if h: a, b = rel(c, i, 'hand_l'), rel(c, i, 'hand_r'); return [(a[k] + b[k]) / 2 for k in range(3)]
    # standing / moving: the SUPPORT foot (lowest; both when within 6 cm) - a pelvis reference would turn a real pose change into a shift
    a, b = rel(c, i, 'foot_l'), rel(c, i, 'foot_r')
    if abs(a[2] - b[2]) < 6.0: return [(a[k] + b[k]) / 2 for k in range(3)]
    return a if a[2] < b[2] else b
def act(v): return [round(v[1], 2), round(-v[0], 2), round(v[2], 2)]
def mont(clipname): return 'AM_Z_' + clipname.split('_', 1)[1]
pairs = set(); clips = set()
for zn, z in Z.Z.items():
    s = [cn(c) for c, n in z[1] for _ in range(n)]; clips |= set(s); pairs |= {(s[i], s[i + 1]) for i in range(len(s) - 1)}
for zn, g in Z.GRID.items():
    idle = cn(g['idle']); st = [cn(x) for x in g['steps']]; mv = [cn(m) for k in ('left', 'right', 'up', 'down') for m in g[k]]
    ex = [[cn(x) for x in g[k]] for k in ('top', 'bottom') if g[k]]
    clips |= set(st + [idle] + mv + [x for e in ex for x in e])
    pairs |= {(st[i], st[i + 1]) for i in range(len(st) - 1)} | {(st[-1], idle), (idle, idle)}
    nodes = [idle] + mv
    pairs |= {(a, b) for a in nodes for b in nodes} | {(a, e[0]) for a in nodes for e in ex} | {(e[i], e[i + 1]) for e in ex for i in range(len(e) - 1)}
for zn, p in Z.PAIRED.items(): clips.add(cn(p['me']))
fix, trav, big = {}, {}, []
# (A, B) -> seconds into B where B's pose continues A's end pose (join_fit.py)
OFFS = {('SphP_BracedHang_Struggle_Loop', 'SphP_BracedHang_Struggle_Mantle'): 0.33, ('SphP_HitWall_Midair2Freehang', 'SphP_Freehang_Struggle_Loop'): 1.25}
fixt, fixs = {}, {}
for a, b in sorted(pairs):
    A, B = clip(a), clip(b)
    if not A or not B: print('MISSING', a, b); continue
    e = len(A['rows']) - 1; j0 = int(round(OFFS.get((a, b), 0.0) * 30.0)); h = hang(A, -1) and hang(B, j0)
    if j0:
        r0, rj = B['rows'][0]['root'], B['rows'][j0]['root']; key = mont(a) + '>' + mont(b)
        fixt[key] = j0 / 30.0; fixs[key] = act(qrot(qinv(r0[3:]), sub(rj[:3], r0[:3])))
    if h: v = sub(ref(A, e, h), ref(B, j0, h))
    else:
        fa = (rel(A, e, 'foot_l'), rel(A, e, 'foot_r')); fb = (rel(B, j0, 'foot_l'), rel(B, j0, 'foot_r'))
        both = abs(fa[0][2] - fa[1][2]) < 6.0 and abs(fb[0][2] - fb[1][2]) < 6.0
        if both: v = [((fa[0][k] + fa[1][k]) - (fb[0][k] + fb[1][k])) / 2 for k in range(3)]
        else:
            # one support foot: the foot that is lower in BOTH poses if any, else pelvis xy + lowest foot z
            la = 0 if fa[0][2] < fa[1][2] else 1; lb = 0 if fb[0][2] < fb[1][2] else 1
            if la == lb: v = sub(fa[la], fb[lb])
            else:
                pa, pb = rel(A, e, 'pelvis'), rel(B, 0, 'pelvis'); v = [pa[0] - pb[0], pa[1] - pb[1], min(fa[0][2], fa[1][2]) - min(fb[0][2], fb[1][2])]
    if dist(v, [0, 0, 0]) > 0.5 or j0: fix[mont(a) + '>' + mont(b)] = act(v)
    res = max(dist(sub(rel(A, e, x), v), rel(B, j0, x)) for x in ('pelvis', 'hand_l', 'hand_r', 'foot_l', 'foot_r'))
    if res > 12: big.append((round(res), a[5:], b[5:]))
for c in sorted(clips):
    C = clip(c)
    if not C: continue
    r0, r1 = C['rows'][0]['root'], C['rows'][-1]['root']; trav[mont(c)] = act(qrot(qinv(r0[3:]), sub(r1[:3], r0[:3])))
nend = 0
for c in sorted(clips):
    C = clip(c)
    if not C: continue
    e = len(C['rows']) - 1; pe = rel(C, e, 'pelvis'); lf = min(rel(C, e, 'foot_l')[2], rel(C, e, 'foot_r')[2]) - 9.0
    v = [pe[0], pe[1] - 5.0, lf]            # capsule goes under the body when the zone ends (blended with the montage blend-out)
    if math.hypot(v[0], v[1]) > 12 or abs(v[2]) > 6: fix[mont(c) + '>END'] = act(v); nend += 1
print('end fixes', nend)
# START fixes (key "None>A": ZPlay looks up GetObjectName(null) = "None"): with the root under the pelvis (chain_norm.py) a first clip that starts
# crouched / mid-stride has its feet above the root; the capsule goes down by that much over the blend-in so the feet stay on the ground.
# Not for clips that start in the air (the capsule is where the body is).
firsts = set(cn(z[1][0][0]) for z in Z.Z.values()) | set(cn(g['steps'][0]) for g in Z.GRID.values()); nst = 0
for c in sorted(firsts):
    C = clip(c)
    if not C or 'Midair' in c or 'fromFalling' in c: continue
    lf = min(rel(C, 0, 'foot_l')[2], rel(C, 0, 'foot_r')[2]) - 9.0
    if abs(lf) > 3.0: fix['None>' + mont(c)] = [0.0, 0.0, round(-lf, 2)]; nst += 1
print('start fixes', nst)
json.dump({'fix': fix, 'trav': trav, 'fixt': fixt, 'fixs': fixs}, open(W + r'\zone_data.json', 'w'))
print('fix pairs', len(fix), 'of', len(pairs), '| trav', len(trav))
for k, v in sorted(fix.items(), key=lambda kv: -dist(kv[1], [0, 0, 0]))[:40]: print('   %-90s %s' % (k.replace('AM_Z_', ''), [round(x) for x in v]))
print('joins whose POSE still differs > 12 cm after the root fix (real pose change, blended over the join):')
for x in sorted(big, reverse=True)[:25]: print('  ', x)

# jit23b.py <label>...: added jitter = visible (pv) vs driver (pd) component-space bone 2nd difference RMS (cm/frame^2) per gait band;
# ratio > 1.3 means the visible-body layers add high-frequency motion on top of the clip. Also the residual of visible-minus-driver
# offset (what the layers add) after a 5-frame moving average.
import json, math, ast, sys
R = 'C:/Users/berat/Documents/Unreal Projects/sphirus_UE59/Saved/Codex/Grip_20261106/rec/'
def gait(sp): return 'idle' if sp < 8 else 'walk' if sp < 230 else 'jog' if sp < 450 else 'sprint'
def P(r, k):
    x = r['hook'].get(k); return ast.literal_eval(x) if isinstance(x, str) else x
for lab in sys.argv[1:]:
    rows = [r for r in json.load(open(R + lab + '.json'))['rows'] if r['hook'].get('pv') and r['hook'].get('pd')]
    segs = {}; cur = None
    for r in rows:
        g = gait(math.hypot(r['vx'], r['vy']))
        if g != cur: segs.setdefault(g, []).append([]); cur = g
        segs[g][-1].append(r)
    for g in ('walk', 'jog', 'sprint'):
        out = {}
        for sg in segs.get(g, []):
            sg = sg[6:-4]
            if len(sg) < 20: continue
            V = [P(r, 'pv') for r in sg]; D = [P(r, 'pd') for r in sg]
            for k in V[0]:
                if k not in D[0]: continue
                for nm, S in (('v', V), ('d', D)):
                    for i in range(1, len(S) - 1):
                        a = [S[i + 1][k][c] - 2 * S[i][k][c] + S[i - 1][k][c] for c in range(3)]
                        out.setdefault((k, nm), []).append(sum(x * x for x in a))
                off = [[V[i][k][c] - D[i][k][c] for c in range(3)] for i in range(len(V))]
                for i in range(2, len(off) - 2):
                    m = [sum(off[j][c] for j in range(i - 2, i + 3)) / 5 for c in range(3)]
                    out.setdefault((k, 'res'), []).append(sum((off[i][c] - m[c]) ** 2 for c in range(3)))
        if not out: continue
        rms = lambda k, n: math.sqrt(sum(out[(k, n)]) / len(out[(k, n)])) if out.get((k, n)) else 0
        ks = sorted({k for k, n in out})
        print('== %s %s: ' % (lab, g) + ' '.join('%s %.2f/%.2f(x%.1f) r%.2f' % (k, rms(k, 'v'), rms(k, 'd'), rms(k, 'v') / max(rms(k, 'd'), 1e-3), rms(k, 'res')) for k in ks if k in ('pelvis', 'spine_05', 'head', 'hand_l', 'hand_r', 'foot_l', 'foot_r', 'lowerarm_l', 'lowerarm_r')))

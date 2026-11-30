# jit23.py <label>...: high-frequency jitter per gait band = RMS of (bone position relative to the capsule) minus its 7-frame centred moving
# average (cm), for head / pelvis / hands / feet; Motion Matching clip switches per second (from the 'gasp' field).
import json, math, ast, sys
R = 'C:/Users/berat/Documents/Unreal Projects/sphirus_UE59/Saved/Codex/Grip_20261106/rec/'
def gait(sp): return 'idle' if sp < 8 else 'walk' if sp < 230 else 'jog' if sp < 450 else 'sprint'
for lab in sys.argv[1:]:
    rows = [r for r in json.load(open(R + lab + '.json'))['rows'] if r['hook'].get('b20')]
    segs = {}; cur = None
    for r in rows:
        g = gait(math.hypot(r['vx'], r['vy']))
        if g != cur: segs.setdefault(g, []).append([]); cur = g
        segs[g][-1].append(r)
    out = []
    for g in ('walk', 'jog', 'sprint'):
        acc = {k: [] for k in ('head', 'pelvis', 'hand_l', 'hand_r', 'foot_l')}; sw = 0; tt = 0
        for sg in segs.get(g, []):
            sg = sg[8:-5]
            if len(sg) < 25: continue
            P = []
            for r in sg:
                b = r['hook']['b20']; b = ast.literal_eval(b) if isinstance(b, str) else b; P.append({k: [b[k][0] - r['x'], b[k][1] - r['y'], b[k][2] - r['z']] for k in acc})
            for k in acc:
                for i in range(3, len(P) - 3):
                    m = [sum(P[j][k][c] for j in range(i - 3, i + 4)) / 7 for c in range(3)]
                    acc[k].append(math.sqrt(sum((P[i][k][c] - m[c]) ** 2 for c in range(3))))
            names = [str(r.get('gasp'))[:40] for r in sg]; sw += sum(1 for i in range(1, len(names)) if names[i] != names[i - 1]); tt += sg[-1]['t'] - sg[0]['t']
        if tt > 0.5:
            out.append('%s: ' % g + ' '.join('%s %.2f' % (k, math.sqrt(sum(x * x for x in v) / len(v))) for k, v in acc.items() if v) + ' | clip switches %.1f/s' % (sw / tt))
    print('== %s | ' % lab + ' || '.join(out))

# sway23.py <label>...: pelvis side sway per gait band - lateral (body right axis) peak-to-peak of the pelvis relative to the capsule over
# each stride, visible (pv) vs driver (pd) component space; pelvis roll from thigh_l -> thigh_r height difference (deg).
import json, math, ast, sys
R = 'C:/Users/berat/Documents/Unreal Projects/sphirus_UE59/Saved/Codex/Grip_20261106/rec/'
def gait(sp): return 'walk' if 60 < sp < 230 else 'jog' if 300 < sp < 450 else 'sprint' if sp >= 500 else None
P = lambda r, k: (lambda x: ast.literal_eval(x) if isinstance(x, str) else x)(r['hook'].get(k))
for lab in sys.argv[1:]:
    rows = [r for r in json.load(open(R + lab + '.json'))['rows'] if r['hook'].get('pv') and r['hook'].get('pd')]
    out = []
    for g in ('walk', 'jog', 'sprint'):
        sg = [r for r in rows if gait(math.hypot(r['vx'], r['vy'])) == g][10:-5]
        if len(sg) < 30: continue
        res = []
        for key in ('pv', 'pd'):
            lat = [P(r, key)['pelvis'][0] for r in sg]               # component X = lateral for the UE mannequin frame
            roll = [math.degrees(math.atan2(P(r, key)['thigh_l'][2] - P(r, key)['thigh_r'][2], abs(P(r, key)['thigh_l'][0] - P(r, key)['thigh_r'][0]) + 1e-3)) for r in sg if 'thigh_l' in P(r, key)]
            w = 20; pp = [max(lat[i:i + w]) - min(lat[i:i + w]) for i in range(0, len(lat) - w, 5)]
            rp = [max(roll[i:i + w]) - min(roll[i:i + w]) for i in range(0, len(roll) - w, 5)] if roll else [0]
            res.append((sum(pp) / len(pp), sum(rp) / len(rp)))
        out.append('%s side %.1f cm (clip %.1f) roll %.1f deg (clip %.1f)' % (g, res[0][0], res[1][0], res[0][1], res[1][1]))
    print('==', lab, ' | '.join(out))

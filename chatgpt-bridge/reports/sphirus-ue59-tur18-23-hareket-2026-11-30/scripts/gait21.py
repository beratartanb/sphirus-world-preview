# gait21.py <label>...: per gait (steady frames): hip-line yaw vs actor yaw (mean = bias, amp), shoulder-line yaw, lateral foot placement
# L/R (asymmetry), step length, visible jitter = rms of the 2nd difference (cm/frame^2) of head / pelvis / hands relative to the capsule,
# CA servo spread.
import json, math, ast, sys
R = 'C:/Users/berat/Documents/Unreal Projects/sphirus_UE59/Saved/Codex/Grip_20261106/rec/'
def gait(sp): return 'idle' if sp < 8 else 'walk' if sp < 220 else 'jog' if sp < 450 else 'sprint'
for lab in sys.argv[1:]:
    rows = [r for r in json.load(open(R + lab + '.json'))['rows'] if r['hook'].get('b20')]; G = {}
    for r in rows:
        b = r['hook']['b20']; b = ast.literal_eval(b) if isinstance(b, str) else b; s = r['hook']['s20']; s = ast.literal_eval(s) if isinstance(s, str) else s
        sp = math.hypot(r['vx'], r['vy']); y = math.radians(r['yaw']); f = (math.cos(y), math.sin(y)); rt = (-f[1], f[0])
        def ang(a, c):
            d = (b[a][0] - b[c][0], b[a][1] - b[c][1]); return math.degrees(math.atan2(d[0] * f[0] + d[1] * f[1], d[0] * rt[0] + d[1] * rt[1]))
        rel = lambda n: [b[n][0], b[n][1], b[n][2]]
        lat = lambda n: (b[n][0] - b['pelvis'][0]) * rt[0] + (b[n][1] - b['pelvis'][1]) * rt[1]
        fw = lambda n: (b[n][0] - b['pelvis'][0]) * f[0] + (b[n][1] - b['pelvis'][1]) * f[1]
        G.setdefault(gait(sp), []).append(dict(t=r['t'], hip=ang('thigh_r', 'thigh_l'), sh=ang('upperarm_r', 'upperarm_l'), fl=lat('foot_l'), fr=lat('foot_r'), ffl=fw('foot_l'), ffr=fw('foot_r'),
                                               head=rel('head'), pel=rel('pelvis'), hl=rel('hand_l'), hr=rel('hand_r'), ca=(s[9], s[10]), toe_l=ang('ball_l', 'foot_l') - 90, toe_r=ang('ball_r', 'foot_r') - 90))
    print('==', lab)
    for g, v in G.items():
        if len(v) < 40 or g == 'idle': continue
        v = v[15:-10]; m = lambda k: sum(x[k] for x in v) / len(v); amp = lambda k: (max(x[k] for x in v) - min(x[k] for x in v)) / 2
        def jit(k):
            a = [math.sqrt(sum((v[i + 1][k][c] - 2 * v[i][k][c] + v[i - 1][k][c]) ** 2 for c in range(3))) for i in range(1, len(v) - 1) if v[i + 1]['t'] - v[i - 1]['t'] < 0.09]
            a.sort(); return (a[len(a) // 2], a[int(len(a) * 0.95)]) if a else (0, 0)
        print('  %-6s n%3d hipYaw mean %+.1f amp %.1f | shYaw mean %+.1f amp %.1f | footLat L %.1f R %.1f | stride fwd range L %.0f R %.0f | toe-out L %+.0f R %+.0f | jit p50/p95 head %.1f/%.1f pelvis %.1f/%.1f handL %.1f/%.1f | CA L %.0f..%.0f R %.0f..%.0f' % (
            g, len(v), m('hip'), amp('hip'), m('sh'), amp('sh'), m('fl'), m('fr'), 2 * amp('ffl'), 2 * amp('ffr'), m('toe_l'), m('toe_r'), *jit('head'), *jit('pel'), *jit('hl'),
            min(x['ca'][0] for x in v), max(x['ca'][0] for x in v), min(x['ca'][1] for x in v), max(x['ca'][1] for x in v)))

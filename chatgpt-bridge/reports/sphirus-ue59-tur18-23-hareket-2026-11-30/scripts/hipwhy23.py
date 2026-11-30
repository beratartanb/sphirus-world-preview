# hipwhy23.py <label>: per hip-in frame, which part (hand / forearm-mid), which test (thigh dist / pelvis block) and guard weights.
import json, math, sys, ast, collections
exec(open('r20/body20.py').read().split('lab = sys.argv[1]')[0].split('R = ')[0])
R = 'C:/Users/berat/Documents/Unreal Projects/sphirus_UE59/Saved/Codex/Grip_20261106/rec/'
def sub(a, b): return [a[i] - b[i] for i in range(3)]
def dot(a, b): return sum(a[i] * b[i] for i in range(3))
def ln(a): return math.sqrt(dot(a, a))
def seg(p, a, b):
    ab = sub(b, a); t = max(0.0, min(1.0, dot(sub(p, a), ab) / max(dot(ab, ab), 1e-6))); return ln(sub(p, [a[i] + ab[i] * t for i in range(3)])), t
for lab in sys.argv[1:]:
    rows = [r for r in json.load(open(R + lab + '.json'))['rows'] if r['hook'].get('b20')]
    C = collections.Counter(); ex = []
    for r in rows:
        b = r['hook']['b20']; b = ast.literal_eval(b) if isinstance(b, str) else b
        up = sub(b['spine_05'], b['pelvis']); u = ln(up); up = [x / u for x in up]
        rt = sub(b['clavicle_r'], b['clavicle_l']); n = ln(rt); rt = [x / n for x in rt]
        y = math.radians(r['yaw']); fw = [math.cos(y), math.sin(y), 0.0]
        sp = math.hypot(r['vx'], r['vy'])
        for s in ('_l', '_r'):
            h = b['hand' + s]; m = [(b['hand' + s][i] + b['lowerarm' + s][i]) / 2 for i in range(3)]
            for nm, p in (('hand', h), ('fmid', m)):
                dd = [seg(p, b['thigh' + q], b['calf' + q]) + (q,) for q in ('_l', '_r')]; d, tt, q = min(dd)
                rel = sub(p, b['pelvis']); inpel = abs(dot(rel, rt)) < 13 and -6 < dot(rel, up) < 14 and abs(dot(rel, fw)) < 9
                if d < 7.5 or inpel:
                    key = (s, nm, 'pel' if inpel and d >= 7.5 else 'thigh%s' % ('same' if q == s else 'X'))
                    C[key] += 1
                    hg = r['hook'].get('ca')
                    if len(ex) < 14: ex.append((round(r['t'], 2), key, round(d, 1), round(tt, 2), [round(dot(rel, v), 1) for v in (fw, rt, up)], round(sp), hg))
                    break
    print('==', lab, len(rows), dict(C))
    for e in ex: print('  ', e)

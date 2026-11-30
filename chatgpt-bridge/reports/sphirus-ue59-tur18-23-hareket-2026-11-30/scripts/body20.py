# body20.py <label> [wallx top]: body-integrity metrics from hk_body20 rows.
#  hipin   : hand or wrist-forearm midpoint inside the thigh/pelvis volume (distance to thigh segment < 7.5 cm, or inside the pelvis block)
#  kneeRev : knee behind the hip-ankle line (reverse bend) by > 3 cm with the leg bent
#  elbRev  : elbow in FRONT of the shoulder-wrist line (hyperextension side) by > 3 cm, body frame from the clavicles / spine
#  pop     : hand / foot moving > 45 cm in one frame relative to the pelvis (snap)
#  inwall  : (wallx given: wall face plane x = wallx, body on -x side) knee / foot / pelvis / hand deeper than 4 cm past the face below top
import json, math, sys, ast
R = 'C:/Users/berat/Documents/Unreal Projects/sphirus_UE59/Saved/Codex/Grip_20261106/rec/'
def sub(a, b): return [a[i] - b[i] for i in range(3)]
def dot(a, b): return sum(a[i] * b[i] for i in range(3))
def ln(a): return math.sqrt(dot(a, a))
def seg(p, a, b):
    ab = sub(b, a); t = max(0.0, min(1.0, dot(sub(p, a), ab) / max(dot(ab, ab), 1e-6))); return ln(sub(p, [a[i] + ab[i] * t for i in range(3)]))
def cross(a, b): return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]
lab = sys.argv[1]; wallx = float(sys.argv[2]) if len(sys.argv) > 2 else None; top = float(sys.argv[3]) if len(sys.argv) > 3 else 1e9
rows = [r for r in json.load(open(R + lab + '.json'))['rows'] if r['hook'].get('b20')]
ev = {k: [] for k in ('hipin', 'kneeRev', 'elbRev', 'pop', 'inwall')}; prev = None
for r in rows:
    b = r['hook']['b20']; b = ast.literal_eval(b) if isinstance(b, str) else b; t = round(r['t'], 2)
    up = sub(b['spine_05'], b['pelvis']); u = ln(up); up = [x / u for x in up]
    rt = sub(b['clavicle_r'], b['clavicle_l']); n = ln(rt); rt = [x / n for x in rt]
    y = math.radians(r['yaw']); fw = [math.cos(y), math.sin(y), 0.0]
    for s in ('_l', '_r'):
        h = b['hand' + s]; m = [(b['hand' + s][i] + b['lowerarm' + s][i]) / 2 for i in range(3)]
        for p in (h, m):
            d = min(seg(p, b['thigh_l'], b['calf_l']), seg(p, b['thigh_r'], b['calf_r']))
            rel = sub(p, b['pelvis']); inpel = abs(dot(rel, rt)) < 13 and -6 < dot(rel, up) < 14 and abs(dot(rel, fw)) < 9
            if d < 7.5 or inpel: ev['hipin'].append(t); break
        hip, kn, an = b['thigh' + s], b['calf' + s], b['foot' + s]
        ax = sub(an, hip); L = ln(ax); 
        if L > 1:
            ax = [x / L for x in ax]; k = sub(kn, hip); off = sub(k, [ax[i] * dot(k, ax) for i in range(3)])
            if dot(off, fw) < -3.0 and ln(off) > 5: ev['kneeRev'].append(t)
        sh, el, wr = b['upperarm' + s], b['lowerarm' + s], b['hand' + s]
        ax = sub(wr, sh); L = ln(ax)
        if L > 1:
            ax = [x / L for x in ax]; k = sub(el, sh); off = sub(k, [ax[i] * dot(k, ax) for i in range(3)])
            if dot(off, fw) > 3.0 and ln(off) > 4 and dot(ax, up) < 0.3: ev['elbRev'].append(t)
        if prev:
            for q in ('hand', 'foot'):
                a0 = sub(prev[q + s], prev['pelvis']); a1 = sub(b[q + s], b['pelvis'])
                if ln(sub(a1, a0)) > 45: ev['pop'].append(t)
        if wallx is not None:
            for q in ('calf', 'foot', 'ball', 'hand', 'lowerarm'):
                if b[q + s][0] > wallx + 4 and b[q + s][2] < top - 3: ev['inwall'].append(t); break
    if wallx is not None and b['pelvis'][0] > wallx + 4 and b['pelvis'][2] < top - 3: ev['inwall'].append(t)
    prev = b
def spans(ts):
    ts = sorted(set(ts)); out = []; 
    for t in ts:
        if out and t - out[-1][1] < 0.12: out[-1][1] = t
        else: out.append([t, t])
    return ' '.join('%.1f-%.1f' % (a, c) for a, c in out[:8])
N = max(len(rows), 1)
print('== %s (%d rows)' % (lab, len(rows)) + ''.join(' | %s %.1f%%' % (k, 100.0 * len(set(v)) / N) for k, v in ev.items()))
for k, v in ev.items():
    if v: print('   %-8s %s' % (k, spans(v)))

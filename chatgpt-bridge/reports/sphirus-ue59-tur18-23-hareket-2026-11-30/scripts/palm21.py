# palm21.py <label>...: wall press hand orientation from hk_body20 (hand, middle_01, index_01, pinky_01). Palm normal sign calibrated on the
# idle frames (hanging hand: palm faces the body). Reports during the press (EN alpha > 0.6): finger direction (world), palm normal . wall
# normal (wall normal = -actor forward here; -1 = palm flat on the wall), finger . up, angle between forearm and hand (wrist bend).
import json, math, ast, sys
R = 'C:/Users/berat/Documents/Unreal Projects/sphirus_UE59/Saved/Codex/Grip_20261106/rec/'
def sub(a, b): return [a[i] - b[i] for i in range(3)]
def dot(a, b): return sum(a[i] * b[i] for i in range(3))
def cross(a, b): return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]
def nrm(a):
    n = math.sqrt(dot(a, a)) or 1.0; return [x / n for x in a]
for lab in sys.argv[1:]:
    rows = [r for r in json.load(open(R + lab + '.json'))['rows'] if r['hook'].get('b20')]; sg = {}; out = {'_l': [], '_r': []}
    for ph in (0, 1):
        for r in rows:
            b = r['hook']['b20']; b = ast.literal_eval(b) if isinstance(b, str) else b; s = r['hook']['s20']; s = ast.literal_eval(s) if isinstance(s, str) else s
            y = math.radians(r['yaw']); fw = [math.cos(y), math.sin(y), 0.0]
            for sd, al in (('_l', s[7]), ('_r', s[8])):
                fd = nrm(sub(b['middle_01' + sd], b['hand' + sd])); n = nrm(cross(fd, sub(b['pinky_01' + sd], b['index_01' + sd])))
                if ph == 0 and r['t'] < 0.8:
                    sg.setdefault(sd, []).append(dot(n, nrm(sub(b['pelvis'], b['hand' + sd]))))
                elif ph == 1 and al > 0.6:
                    k = 1.0 if sum(sg[sd]) > 0 else -1.0; pn = [k * x for x in n]; fa = nrm(sub(b['hand' + sd], b['lowerarm' + sd]))
                    out[sd].append((dot(pn, [-x for x in fw]), fd[2], math.degrees(math.acos(max(-1, min(1, dot(fd, fa))))), dot(fd, fw), b['hand' + sd][2] - (r['z'] - 88)))
    print('==', lab)
    for sd, v in out.items():
        if v: print('  hand%s n%d | palm.wallN %+.2f (want -1) | finger.up %+.2f | finger.fwd %+.2f | wrist bend %.0f deg | hand height %.0f cm' % ((sd, len(v)) + tuple(sum(x[i] for x in v) / len(v) for i in (0, 1, 3, 2, 4))))

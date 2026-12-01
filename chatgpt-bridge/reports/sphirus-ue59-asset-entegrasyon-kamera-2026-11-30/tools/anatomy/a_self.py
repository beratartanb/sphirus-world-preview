# a_self.py <label> [min_depth]: self-intersection of the body in a recording, driver (D) vs visible (V), from limb capsules (bone segment + radius).
# depth = r1 + r2 - distance(segment, segment); > 0 means the two limbs overlap by that many cm. Reported per montage / state.
import sys, math
sys.path.insert(0, r'C:\Users\berat\Documents\Unreal Projects\sphirus_UE59\Tools\Anatomy_20261201')
import an
CAPS = {  # name: (bone a, bone b, radius cm)
 'uarm_l': ('upperarm_l', 'lowerarm_l', 4.2), 'uarm_r': ('upperarm_r', 'lowerarm_r', 4.2),
 'farm_l': ('lowerarm_l', 'hand_l', 3.3), 'farm_r': ('lowerarm_r', 'hand_r', 3.3),
 'hand_l': ('hand_l', 'middle_03_l', 2.6), 'hand_r': ('hand_r', 'middle_03_r', 2.6),
 'thigh_l': ('thigh_l', 'calf_l', 7.0), 'thigh_r': ('thigh_r', 'calf_r', 7.0),
 'calf_l': ('calf_l', 'foot_l', 4.8), 'calf_r': ('calf_r', 'foot_r', 4.8),
 'foot_l': ('foot_l', 'ball_l', 3.6), 'foot_r': ('foot_r', 'ball_r', 3.6),
 'belly': ('pelvis', 'spine_03', 10.5), 'chest': ('spine_03', 'spine_05', 11.5), 'head': ('neck_01', 'head', 7.5)}
ARMS = ['uarm_l', 'uarm_r', 'farm_l', 'farm_r', 'hand_l', 'hand_r']; LEGS = ['thigh_l', 'thigh_r', 'calf_l', 'calf_r', 'foot_l', 'foot_r']
PAIRS = []
for a in ARMS:
    for b in LEGS + ['belly', 'chest', 'head']:
        if a.startswith('uarm') and b in ('chest', 'head'): continue          # shoulder joint sits in the chest
        PAIRS.append((a, b))
PAIRS += [('farm_l', 'farm_r'), ('hand_l', 'hand_r'), ('farm_l', 'uarm_r'), ('farm_r', 'uarm_l'), ('hand_l', 'farm_r'), ('hand_r', 'farm_l'), ('hand_l', 'uarm_r'), ('hand_r', 'uarm_l'),
          ('calf_l', 'calf_r'), ('calf_l', 'thigh_r'), ('calf_r', 'thigh_l'), ('foot_l', 'calf_r'), ('foot_r', 'calf_l'), ('foot_l', 'foot_r'), ('foot_l', 'thigh_r'), ('foot_r', 'thigh_l'),
          ('calf_l', 'belly'), ('calf_r', 'belly'), ('foot_l', 'belly'), ('foot_r', 'belly'), ('calf_l', 'chest'), ('calf_r', 'chest')]
def segd(p1, q1, p2, q2):
    d1 = an.sub(q1, p1); d2 = an.sub(q2, p2); r = an.sub(p1, p2)
    a = sum(x * x for x in d1); e = sum(x * x for x in d2); f = sum(d2[i] * r[i] for i in range(3))
    if a < 1e-9 and e < 1e-9: return an.dist(p1, p2)
    if a < 1e-9: s = 0.0; t = min(1.0, max(0.0, f / e))
    else:
        c = sum(d1[i] * r[i] for i in range(3))
        if e < 1e-9: t = 0.0; s = min(1.0, max(0.0, -c / a))
        else:
            b = sum(d1[i] * d2[i] for i in range(3)); den = a * e - b * b
            s = min(1.0, max(0.0, (b * f - c * e) / den)) if den > 1e-9 else 0.0
            t = (b * s + f) / e
            if t < 0: t = 0.0; s = min(1.0, max(0.0, -c / a))
            elif t > 1: t = 1.0; s = min(1.0, max(0.0, (b - c) / a))
    c1 = [p1[i] + d1[i] * s for i in range(3)]; c2 = [p2[i] + d2[i] * t for i in range(3)]
    return an.dist(c1, c2)
def depths(pose):
    out = {}
    for a, b in PAIRS:
        A = CAPS[a]; B = CAPS[b]
        if any(k not in pose for k in (A[0], A[1], B[0], B[1])): continue
        out[a + '/' + b] = A[2] + B[2] - segd(pose[A[0]], pose[A[1]], pose[B[0]], pose[B[1]])
    return out
def run(label, mind=1.5, quiet=False):
    rows = an.rec(label); st = {}
    for r in rows:
        k = r.get('mont') or ('crouch' if r.get('cr') else r.get('mode', '?')); k = str(k).replace('AM_Z_', '').replace('MOVE_', '')
        for tag in ('D', 'V'):
            for p, d in depths(r[tag]).items():
                e = st.setdefault(k, {}).setdefault(p, {'D': [], 'V': []}); e[tag].append(d)
    res = []
    for k, ps in st.items():
        for p, e in ps.items():
            n = len(e['V']); dm = max(e['D']) if e['D'] else 0; vm = max(e['V']) if e['V'] else 0
            vf = sum(1 for x in e['V'] if x > mind) / max(1, n); df = sum(1 for x in e['D'] if x > mind) / max(1, len(e['D']))
            if vm > mind or dm > mind: res.append((k, p, n, dm, df, vm, vf))
    res.sort(key=lambda x: -x[5])
    if not quiet:
        print(label, 'frames', len(rows)); print('%-44s %-16s %5s | D max  D%%  | V max  V%%' % ('state', 'pair', 'n'))
        for k, p, n, dm, df, vm, vf in res[:40]: print('%-44s %-16s %5d | %5.1f %4.0f | %5.1f %4.0f' % (k[:44], p, n, dm, df * 100, vm, vf * 100))
    return res
if __name__ == '__main__': run(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1.5)

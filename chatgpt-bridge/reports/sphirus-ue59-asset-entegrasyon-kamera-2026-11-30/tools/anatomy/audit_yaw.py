# audit_yaw.py: clips where the BODY turns but the root does not (or the reverse): hip-line heading change vs root yaw change over the clip.
# Such a clip breaks every join after it (the next clip is 90-180 deg off relative to the capsule). Fix: yaw_norm.py.
import sys, math, os, json
sys.path.insert(0, r'C:\Users\berat\Documents\Unreal Projects\sphirus_UE59\Tools\Anatomy_20261201'); from an import *
def yaw_of(q): return math.degrees(math.atan2(2 * (q[3] * q[2] + q[0] * q[1]), 1 - 2 * (q[1] * q[1] + q[2] * q[2])))
def face(r):
    a, b = r['thigh_l'], r['thigh_r']; return math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))
def wrap(d): return (d + 180) % 360 - 180
out = []
D = os.path.join(W, 'clip')
for f in sorted(os.listdir(D)):
    R = json.load(open(os.path.join(D, f)))['rows']
    if 'thigh_l' not in R[0]: continue
    d_face = wrap(face(R[-1]) - face(R[0])); d_root = wrap(yaw_of(R[-1]['root'][3:]) - yaw_of(R[0]['root'][3:]))
    lvl = max(abs(R[0]['thigh_l'][2] - R[0]['thigh_r'][2]), abs(R[-1]['thigh_l'][2] - R[-1]['thigh_r'][2]))
    e = wrap(d_face - d_root)
    if abs(e) > 35 and lvl < 14: out.append((round(e), round(d_face), round(d_root), f[:-5]))
print('body turn minus root turn > 35 deg (body turn, root turn, clip):')
for o in sorted(out, key=lambda x: -abs(x[0])): print('  %5d  (%5d, %5d)  %s' % o)

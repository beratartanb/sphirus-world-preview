# an.py: helpers for recordings (Saved/UE59Work/anat/rec) and clip samples (anat/clip). Pure python.
import json, math, os
W = r'C:\Users\berat\Documents\Unreal Projects\sphirus_UE59\Saved\UE59Work\anat'
def qrot(q, v):
    x, y, z, w = q; vx, vy, vz = v
    tx = 2 * (y * vz - z * vy); ty = 2 * (z * vx - x * vz); tz = 2 * (x * vy - y * vx)
    return [vx + w * tx + (y * tz - z * ty), vy + w * ty + (z * tx - x * tz), vz + w * tz + (x * ty - y * tx)]
def qinv(q): return [-q[0], -q[1], -q[2], q[3]]
def sub(a, b): return [a[i] - b[i] for i in range(3)]
def dist(a, b): return math.sqrt(sum((a[i] - b[i]) ** 2 for i in range(3)))
def rec(label): return json.load(open(os.path.join(W, 'rec', label + '.json')))['rows']
_c = {}
def clip(name):
    if name not in _c:
        p = os.path.join(W, 'clip', name + '.json'); _c[name] = json.load(open(p)) if os.path.exists(p) else None
    return _c[name]
def comp(row, tag, bone):   # world -> driver component space
    ct = row['ct']; return qrot(qinv(ct[3:]), sub(row[tag][bone], ct[:3]))
def clip_rel(c, t, bone):   # bone relative to the clip root (root-locked pose as the game shows it)
    rows = c['rows']; i = min(len(rows) - 1, max(0, int(round(t * 30.0)))); r = rows[i]
    return qrot(qinv(r['root'][3:]), sub(r[bone][:3], r['root'][:3]))
MAP = json.load(open(os.path.join(W, 'mont_map.json'))) if os.path.exists(os.path.join(W, 'mont_map.json')) else {}

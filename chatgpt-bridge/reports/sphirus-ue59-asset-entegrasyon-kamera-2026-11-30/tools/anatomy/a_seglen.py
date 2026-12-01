# a_seglen.py <label>: per montage instance: duration, capsule travel in the zone frame (fwd,right,up) vs the clip's root travel (zone_data trav)
import sys, json, math; sys.path.insert(0, r'C:\Users\berat\Documents\Unreal Projects\sphirus_UE59\Tools\Anatomy_20261201'); from an import *
R = rec(sys.argv[1]); D = json.load(open(W + r'\zone_data.json')); segs = []; cur = None
for r in R:
    key = (r['mont'], r['mpos'] < (cur[3] if cur else 0) - 0.2)
    if cur is None or r['mont'] != cur[0] or r['mpos'] < cur[3] - 0.2:
        if cur: segs.append(cur)
        cur = [r['mont'], r, r, r['mpos']]
    cur[2] = r; cur[3] = r['mpos']
segs.append(cur)
for m, a, b, _ in segs:
    if not m: continue
    y = math.radians(a['yaw']); d = sub(b['c'], a['c']); loc = [d[0] * math.cos(y) + d[1] * math.sin(y), -d[0] * math.sin(y) + d[1] * math.cos(y), d[2]]
    print('%-40s %5.2fs pos %4.2f..%4.2f capsule %s clip %s yaw %+.0f' % (m[5:45], b['t'] - a['t'], a['mpos'], b['mpos'], [round(x) for x in loc], [round(x) for x in D['trav'].get(m, [0, 0, 0])], b['yaw'] - a['yaw']))

# a_pin.py <label> ...: visible vs driver distance of hands / feet while a zone montage plays (p50 / p95 / max, cm) + frames over 10 cm.
import sys; sys.path.insert(0, r'C:\Users\berat\Documents\Unreal Projects\sphirus_UE59\Tools\Anatomy_20261201')
import an
def pct(v, p): v = sorted(v); return v[min(len(v) - 1, int(p * len(v)))] if v else 0
def run(label):
    rows = [r for r in an.rec(label) if r.get('mont')]; o = {}
    for g, bs in (('hand', ('hand_l', 'hand_r')), ('foot', ('foot_l', 'foot_r'))):
        v = [an.dist(r['V'][b], r['D'][b]) for r in rows for b in bs if b in r['V'] and b in r['D']]
        o[g] = (round(pct(v, .5), 1), round(pct(v, .95), 1), round(max(v), 1) if v else 0, sum(1 for x in v if x > 10))
    return len(rows), o
if __name__ == '__main__':
    for l in sys.argv[1:]:
        try: n, o = run(l); print('%-12s n %4d  hand p50/p95/max %5.1f %5.1f %5.1f (>10: %3d)   foot %5.1f %5.1f %5.1f (>10: %3d)' % ((l, n) + o['hand'] + o['foot']))
        except Exception as e: print(l, 'ERR', e)

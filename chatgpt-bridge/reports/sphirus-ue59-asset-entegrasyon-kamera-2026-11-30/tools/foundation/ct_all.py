# ct_all.py TAG [TAG2]: a_ct.run over every recorded zone of a sweep tag; summary (and a side-by-side with a second tag); -> anat/ct_all_<TAG>.json
import sys, os, json, glob
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, 'C:/Users/berat/Documents/Unreal Projects/sphirus_UE59/Tools/Anatomy_20261201')
import an, a_ct
def allz(tag):
    out = {}
    for f in sorted(glob.glob(os.path.join(an.W, 'rec', tag + '_*.json'))):
        z = os.path.basename(f)[len(tag) + 1:-5]
        try:
            r = a_ct.run(tag + '_' + z, True)
            if r: out[z] = r
        except Exception as e: print(z, 'ERR', repr(e))
    json.dump(out, open(os.path.join(an.W, 'ct_all_%s.json' % tag), 'w')); return out
def summ(o):
    def cnt(f): return sum(1 for r in o.values() if f(r))
    return {'zones': len(o), 'elbow contact p95 > 20': cnt(lambda r: r['elbow_c'][3] and r['elbow_c'][1] > 20), 'elbow free p95 > 20': cnt(lambda r: r['elbow_f'][1] > 20),
            'knee contact p95 > 20': cnt(lambda r: r['knee_c'][3] and r['knee_c'][1] > 20), 'knee free p95 > 20': cnt(lambda r: r['knee_f'][1] > 20),
            'hand contact off p95 > 3 cm': cnt(lambda r: r['hand_off'][1] > 3), 'foot contact off p95 > 5 cm': cnt(lambda r: r['foot_off'][1] > 5),
            'hand extra slide max > 3 cm': cnt(lambda r: r['hand_slide'][1] > 3), 'foot extra slide max > 3 cm': cnt(lambda r: r['foot_slide'][1] > 3), 'pop > 6 cm in one frame': cnt(lambda r: r['pop'][0] > 6)}
if __name__ == '__main__':
    A = allz(sys.argv[1]); sa = summ(A); B = allz(sys.argv[2]) if len(sys.argv) > 2 else None; sb = summ(B) if B else {}
    for k in sa: print('%-32s %4s %s' % (k, sa[k], ('| %4s' % sb[k]) if B else ''))
    w = sorted(A.items(), key=lambda kv: -max(kv[1]['elbow_c'][1], kv[1]['elbow_f'][1], kv[1]['knee_c'][1], kv[1]['knee_f'][1]))[:14]
    print('pops:', sorted(((r['pop'][0], z, r['pop'][1]) for z, r in A.items()), reverse=True)[:16])
    for z, r in w: print('%-24s elbow c/f p95 %4.1f %4.1f knee c/f p95 %4.1f %4.1f | hand off %4.1f slide %4.1f | foot off %4.1f slide %4.1f' % (z, r['elbow_c'][1], r['elbow_f'][1], r['knee_c'][1], r['knee_f'][1], r['hand_off'][1], r['hand_slide'][1], r['foot_off'][1], r['foot_slide'][1]))

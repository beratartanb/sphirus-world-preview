# iso_cmp.py [clip ...]: offline comparison of the isolated retarget variants (iso_make.txt) against the source clip.
# Per clip and variant: joint-angle error vs the source (knee, elbow, hip, shoulder; mean / max deg), hand and foot position vs the source
# (relative to the root; unscaled and scaled by S), and limb self-overlap (body capsules, caps.json when calibrated).
import sys, json, math, os, glob
sys.path.insert(0, r'C:\Users\berat\Documents\Unreal Projects\sphirus_UE59\Tools\Anatomy_20261201'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import an, a_self
W = r'C:\Users\berat\Documents\Unreal Projects\sphirus_UE59\Saved\UE59Work\found\iso'; S = 1.075
def ang(a, b, c, d):   # angle between a->b and c->d (deg)
    u = an.sub(b, a); v = an.sub(d, c); n = math.sqrt(sum(x * x for x in u) * sum(x * x for x in v))
    return math.degrees(math.acos(max(-1.0, min(1.0, sum(u[i] * v[i] for i in range(3)) / n)))) if n > 1e-6 else 0.0
J = {'knee': ('thigh_%s', 'calf_%s', 'calf_%s', 'foot_%s'), 'elbow': ('upperarm_%s', 'lowerarm_%s', 'lowerarm_%s', 'hand_%s'), 'hip': ('pelvis', 'spine_03', 'thigh_%s', 'calf_%s'), 'shoulder': ('spine_03', 'spine_05', 'upperarm_%s', 'lowerarm_%s'), 'ankle': ('calf_%s', 'foot_%s', 'foot_%s', 'ball_%s')}
def load(v, c):
    p = os.path.join(W, v, c + '.json'); return json.load(open(p))['rows'] if os.path.exists(p) else None
def P(r, b): return r[b][:3]
def rel(r, b): return an.qrot(an.qinv(r['root'][3:]), an.sub(r[b][:3], r['root'][:3]))
def cmp(c, variants=('cur', 'fk', 'sc')):
    src = load('src', c); out = {}
    for v in variants:
        R = load(v, c)
        if not R or not src: continue
        n = min(len(R), len(src)); st = {}
        for k in range(n):
            a = src[k]; b = R[k]
            for j, t in J.items():
                for s in 'lr':
                    bs = [x % s if '%' in x else x for x in t]
                    e = ang(*[P(b, x) for x in bs]) - ang(*[P(a, x) for x in bs]); st.setdefault(j, []).append(e)
            for e in ('hand', 'foot'):
                for s in 'lr':
                    pa = rel(a, e + '_' + s); pb = rel(b, e + '_' + s)
                    st.setdefault(e + '_d', []).append(an.dist(pa, pb)); st.setdefault(e + '_ds', []).append(an.dist([x * S for x in pa], pb))
            dd = a_self.depths({x: P(b, x) for x in b if x != 't'}); ds = a_self.depths({x: P(a, x) for x in a if x != 't'})
            st.setdefault('self', []).append(max(dd.values())); st.setdefault('self_src', []).append(max(ds.values()))
            st.setdefault('self_x', []).append(max(dd[p] - max(ds[p], 0.0) for p in dd))
        out[v] = {k: (sum(abs(x) for x in xs) / len(xs), max(xs) if k.startswith('self') else max(xs, key=abs)) for k, xs in st.items()}
    return out
if __name__ == '__main__':
    cs = sys.argv[1:] or sorted(os.path.basename(f)[:-5] for f in glob.glob(os.path.join(W, 'src', '*.json')))
    print('%-46s %-4s | knee      elbow     hip       shoulder  ankle   (mean/max deg) | hand d  hand ds | foot d  foot ds | self max (src) extra' % ('clip', 'var'))
    allr = {}
    for c in cs:
        r = cmp(c); allr[c] = r
        for v, o in r.items():
            print('%-46s %-4s | %s | %4.1f %5.1f %4.1f %5.1f | %4.1f %5.1f %4.1f %5.1f | %5.1f (%5.1f) %5.1f' % (c[:46], v, ' '.join('%3.0f/%4.0f' % o[j] for j in J), o['hand_d'][0], o['hand_d'][1], o['hand_ds'][0], o['hand_ds'][1], o['foot_d'][0], o['foot_d'][1], o['foot_ds'][0], o['foot_ds'][1], o['self'][1], o['self_src'][1], o['self_x'][1]))
    json.dump(allr, open(os.path.join(W, 'iso_cmp.json'), 'w'))

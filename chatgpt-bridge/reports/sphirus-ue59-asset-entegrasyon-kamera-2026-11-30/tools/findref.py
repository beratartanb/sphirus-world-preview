import os, sys
root = sys.argv[1]; pats = [p.encode() for p in sys.argv[2:]]
for dp, dn, fn in os.walk(root):
    for f in fn:
        if not f.endswith(('.uasset', '.umap')): continue
        p = os.path.join(dp, f); b = open(p, 'rb').read(1500000)
        hit = [q.decode() for q in pats if q in b]
        if hit: print(p[len(root):], hit)

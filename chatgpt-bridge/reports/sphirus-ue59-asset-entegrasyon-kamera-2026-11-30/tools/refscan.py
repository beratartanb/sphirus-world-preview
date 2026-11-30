# Scan .uasset/.umap name tables (raw bytes) for /Game/<root> and /Script/<module> references.
import os, re, sys, collections, json
root = sys.argv[1]; own = sys.argv[2] if len(sys.argv) > 2 else None
g = collections.Counter(); s = collections.Counter(); files = 0; ext_examples = collections.defaultdict(set)
rg = re.compile(rb'/Game/([A-Za-z0-9_\-]+)(/[A-Za-z0-9_/\-\.]*)?'); rs = re.compile(rb'/Script/([A-Za-z0-9_]+)')
for dp, dn, fn in os.walk(root):
    for f in fn:
        if not f.endswith(('.uasset', '.umap')): continue
        files += 1
        b = open(os.path.join(dp, f), "rb").read(1500000)
        for m in set(rg.findall(b)):
            r = m[0].decode(errors='ignore'); g[r] += 1
            if own and r != own and len(ext_examples[r]) < 4: ext_examples[r].add(('/Game/' + r + m[1].decode(errors='ignore'))[:110])
        for m in set(rs.findall(b)): s[m.decode()] += 1
print('files', files)
print('GAME roots', dict(g.most_common(30)))
print('SCRIPT', dict(s.most_common(60)))
for k, v in ext_examples.items(): print('EXT', k, sorted(v))

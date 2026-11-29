import unreal as u
hits = []
for n in dir(u):
    if any(k in n.lower() for k in ('mode', 'tooltab')):
        try:
            o = getattr(u, n); fs = [f for f in dir(o) if 'activ' in f.lower() or 'mode' in f.lower()]
            if fs: hits.append((n, fs[:12]))
        except Exception: pass
print('MODEPROBE', len(hits))
for h in hits[:60]: print('MP', h)

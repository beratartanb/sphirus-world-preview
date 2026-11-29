import json, sys
for l in sys.argv[1:]:
    r=[x for x in json.load(open('Saved/Codex/Grip_20261106/rec/'+l+'.json'))['rows'] if x['hook'].get('cam')]
    cs=[x['hook'].get('camset') for x in r if x['hook'].get('camset')]
    print(l, 'err', [x['hook'].get('camerr') for x in r if x['hook'].get('camerr')][:1], 'set', cs[:1], 'ctx', [x['hook'].get('camctx') for x in r[::60]])
    for a,b,nm in ((0.5,1.9,'base'),(2.2,5.8,'inspect'),(8.2,10.5,'resonance'),(11,13.5,'after')):
        s=[x['hook']['cam'] for x in r if a<=x['t']<=b]
        if len(s)>5:
            f=lambda j:[abs(s[i+1][j]-2*s[i][j]+s[i-1][j]) for i in range(1,len(s)-1)]
            m=lambda v:sum(v)/len(v)
            print('  %-9s accel pitch %.4f yaw %.4f roll %.4f deg/f2 | z %.3f cm/f2 | range p %.2f y %.2f r %.2f deg z %.2f cm' % (nm, m(f(3)), m(f(4)), m(f(5)), m(f(2)),
                  max(x[3] for x in s)-min(x[3] for x in s), max(x[4] for x in s)-min(x[4] for x in s), max(x[5] for x in s)-min(x[5] for x in s), max(x[2] for x in s)-min(x[2] for x in s)))

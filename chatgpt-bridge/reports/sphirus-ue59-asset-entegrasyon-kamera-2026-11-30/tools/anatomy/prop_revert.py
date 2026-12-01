# prop_revert.py zone ...: undo prop_fit.json edits for zones whose END STATE changed in the battery (lab_test2): the carved face was the support the
# zone ends on. The boxes go back to their size before the fit (from the logged face moves), their lips are dropped. 'Zone:lips' drops only the lips
# whose clip name contains the text after the colon (e.g. BracedHang:Mantle). Then run prop_apply.txt on the lab level.
import sys, json, re
P = r'C:\Users\berat\Documents\Unreal Projects\sphirus_UE59\Tools\Anatomy_20261201\prop_fit.json'; F = json.load(open(P))
for a in sys.argv[1:]:
    zn, _, part = a.partition(':'); r = F.get(zn)
    if not r: print(zn, 'not in fit'); continue
    if part:
        logs = [l for l in r['log'] if l.startswith('lip ')]; keep = []
        for lip, lg in zip(r['lips'], logs):
            if part not in lg: keep.append(lip)
        print(zn, 'lips', len(r['lips']), '->', len(keep)); r['lips'] = keep; r['log'].append('lips for %s dropped (end state)' % part); continue
    for l in r['log']:
        m = re.match(r'(\S+) ([xyz][01]) -(\d+)$', l)
        if not m or m.group(1) not in r['boxes']: continue
        b = r['boxes'][m.group(1)]; i = 'xyz'.index(m.group(2)[0]); mv = float(m.group(3)); sg = 1.0 if m.group(2)[1] == '1' else -1.0
        b[i] += sg * mv / 2.0; b[i + 3] += mv
    r['lips'] = []; r['log'].append('REVERTED: end state changed in the battery'); print(zn, 'reverted', r['boxes'])
json.dump(F, open(P, 'w'), indent=0)

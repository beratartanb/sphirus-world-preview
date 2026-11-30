# st20.py <label>...: compact state timeline (changes only): t, x, z, speed, vz, mode, CT_State/Kind/L, LG, TRK, MC, WR, montage
import json, math, ast, sys
for lab in sys.argv[1:]:
    rows = json.load(open('C:/Users/berat/Documents/Unreal Projects/sphirus_UE59/Saved/Codex/Grip_20261106/rec/%s.json' % lab))['rows']; print('==', lab); last = None
    for r in rows:
        s = r['hook'].get('s20'); s = ast.literal_eval(s) if isinstance(s, str) else s
        if not s: continue
        key = (s[0], s[1], s[3], s[4], s[5], s[6], s[-1], str(r.get('mont'))[:28])
        if key != last:
            print(' %5.2f x %6.0f z %4.0f v %3.0f vz %4.0f %s CT %g/%g/%g LG %g TRK %g MC %g WR %g | %s' % (r['t'], r['x'], r['z'], math.hypot(r['vx'], r['vy']), r['vz'], s[-1], s[0], s[1], s[2], s[3], s[4], s[5], s[6], str(r.get('mont'))[:44])); last = key

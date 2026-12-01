# a_reg.py <label>: regression summary per state: frames, DB set, driver feet / pelvis vs capsule bottom (body sunk / floating), visible-vs-driver errors,
# worst frame-to-frame pop of the visible pelvis relative to the capsule, stuck states at the end.
import sys, math; sys.path.insert(0, r'C:\Users\berat\Documents\Unreal Projects\sphirus_UE59\Tools\Anatomy_20261201'); from an import *
R = rec(sys.argv[1]); G = {}; prev = None
def state(r):
    sp = math.hypot(r['v'][0], r['v'][1]); db = str(r.get('a', {}).get('CurrentSelectedDatabase', '')); mm = str(r.get('a', {}).get('MovementMode', ''))
    if r['mont']: return 'montage'
    if r['mode'] == 'MOVE_FALLING': return 'air'
    if 'SLID' in mm.upper() or 'Slide' in db: return 'slide'
    if r['cr']: return 'crouch-move' if sp > 30 else 'crouch-idle'
    if 'Land' in db: return 'landing'
    return 'idle' if sp < 15 else ('walk' if sp < 260 else ('run' if sp < 500 else 'sprint'))
for r in R:
    s = state(r); g = G.setdefault(s, dict(n=0, db=set(), lf=[], pel=[], hand=[], foot=[], pop=0.0)); bot = r['c'][2] - r['hh']
    g['n'] += 1; g['db'].add(str(r.get('a', {}).get('CurrentSelectedDatabase', '')).replace('PSD_', '')[:26])
    g['lf'].append(min(r['D']['foot_l'][2], r['D']['foot_r'][2]) - bot); g['pel'].append(r['D']['pelvis'][2] - bot)
    g['hand'].append(max(dist(r['V']['hand_l'], r['D']['hand_l']), dist(r['V']['hand_r'], r['D']['hand_r']))); g['foot'].append(max(dist(r['V']['foot_l'], r['D']['foot_l']), dist(r['V']['foot_r'], r['D']['foot_r'])))
    if prev is not None:
        a = sub(r['V']['pelvis'], r['c']); b = sub(prev['V']['pelvis'], prev['c']); g['pop'] = max(g['pop'], dist(a, b))
    prev = r
print('state        n   low foot over capsule bottom   pelvis over bottom   V-D hand mean/max  foot mean/max  pelvis pop/frame  DBs')
for s, g in G.items():
    print('%-12s %3d  %6.1f .. %5.1f              %5.1f .. %5.1f      %5.1f /%5.1f     %4.1f /%5.1f   %5.1f   %s' % (s, g['n'], min(g['lf']), max(g['lf']), min(g['pel']), max(g['pel']), sum(g['hand']) / g['n'], max(g['hand']), sum(g['foot']) / g['n'], max(g['foot']), g['pop'], sorted(g['db'])[:5]))
e = R[-1]; print('END: mode %s crouched %s montage "%s" speed %.0f pelvis-bottom %.1f' % (e['mode'], e['cr'], e['mont'], math.hypot(e['v'][0], e['v'][1]), e['D']['pelvis'][2] - (e['c'][2] - e['hh'])))

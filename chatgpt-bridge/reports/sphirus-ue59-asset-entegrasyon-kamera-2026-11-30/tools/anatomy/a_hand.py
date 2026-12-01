# a_hand.py <label>: which visible-body layer is active when the visible hand leaves the driver hand. Buckets by state; prints layer magnitudes.
import sys, math; sys.path.insert(0, r'C:\Users\berat\Documents\Unreal Projects\sphirus_UE59\Tools\Anatomy_20261201'); from an import *
R = rec(sys.argv[1]); t0 = R[0]['t']
def mag(v): return math.sqrt(sum(x * x for x in v)) if isinstance(v, list) else abs(v) if isinstance(v, (int, float)) else 0
def state(r):
    sp = math.hypot(r['v'][0], r['v'][1]); db = str(r['a'].get('CurrentSelectedDatabase', ''))
    if r['mode'] == 'MOVE_FALLING': return 'air'
    if r['cr']: return 'crouch-move' if sp > 30 else 'crouch-idle'
    if 'Land' in db: return 'landing'
    return 'idle' if sp < 15 else ('walk' if sp < 260 else 'run')
G = {}
for r in R:
    g = G.setdefault(state(r), []); b = r['b']; ct = r['ct']
    off = lambda bn: qrot(qinv(ct[3:]), sub(r['V'][bn], r['D'][bn]))
    g.append(dict(hl=dist(r['V']['hand_l'], r['D']['hand_l']), hr=dist(r['V']['hand_r'], r['D']['hand_r']), ol=off('hand_l'), orr=off('hand_r'), b=b, p=r.get('p', {}), t=r['t'] - t0))
keys = [k for k in R[0]['b']]
print('state        n   hand_l mean/max  hand_r mean/max | mean layer magnitudes (deg or weight)')
for s, g in G.items():
    n = len(g); ml = lambda k: sum(mag(x['b'][k]) for x in g) / n
    print('%-12s %3d  %5.1f /%5.1f    %5.1f /%5.1f | %s' % (s, n, sum(x['hl'] for x in g) / n, max(x['hl'] for x in g), sum(x['hr'] for x in g) / n, max(x['hr'] for x in g), ' '.join('%s %.1f' % (k, ml(k)) for k in keys if ml(k) > 0.05)))
    w = max(g, key=lambda x: max(x['hl'], x['hr']))
    print('             worst t=%.2f offL(left,fwd,up) %s offR %s pawn %s' % (w['t'], [round(x) for x in w['ol']], [round(x) for x in w['orr']], {k: round(v, 2) if isinstance(v, float) else v for k, v in w['p'].items()}))

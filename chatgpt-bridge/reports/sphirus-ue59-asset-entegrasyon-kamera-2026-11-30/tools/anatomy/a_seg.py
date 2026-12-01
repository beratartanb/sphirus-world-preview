# a_seg.py <label>: segment DIRECTION error visible vs driver (deg) per state + segment lengths (cm). Separates retarget angle errors from proportions.
import sys, math; sys.path.insert(0, r'C:\Users\berat\Documents\Unreal Projects\sphirus_UE59\Tools\Anatomy_20261201'); from an import *
R = rec(sys.argv[1])
SEG = [('clav_l', 'clavicle_l', 'upperarm_l'), ('clav_r', 'clavicle_r', 'upperarm_r'), ('uarm_l', 'upperarm_l', 'lowerarm_l'), ('uarm_r', 'upperarm_r', 'lowerarm_r'), ('farm_l', 'lowerarm_l', 'hand_l'), ('farm_r', 'lowerarm_r', 'hand_r'),
       ('thigh_l', 'thigh_l', 'calf_l'), ('thigh_r', 'thigh_r', 'calf_r'), ('calf_l', 'calf_l', 'foot_l'), ('calf_r', 'calf_r', 'foot_r'), ('spine', 'pelvis', 'spine_05'), ('neck', 'spine_05', 'head'), ('hand_l', 'hand_l', 'middle_01_l'), ('hand_r', 'hand_r', 'middle_01_r')]
def ang(a, b):
    la = math.sqrt(sum(x * x for x in a)); lb = math.sqrt(sum(x * x for x in b))
    return math.degrees(math.acos(max(-1, min(1, sum(x * y for x, y in zip(a, b)) / max(1e-6, la * lb)))))
def state(r):
    sp = math.hypot(r['v'][0], r['v'][1]); db = str(r.get('a', {}).get('CurrentSelectedDatabase', ''))
    if r['mont']: return 'montage'
    if r['mode'] == 'MOVE_FALLING': return 'air'
    if r['cr']: return 'crouch-move' if sp > 30 else 'crouch-idle'
    if 'Land' in db: return 'landing'
    return 'idle' if sp < 15 else ('walk' if sp < 260 else 'run')
G = {}
for r in R:
    g = G.setdefault(state(r), {s[0]: [] for s in SEG})
    for n, a, b in SEG: g[n].append(ang(sub(r['D'][b], r['D'][a]), sub(r['V'][b], r['V'][a])))
r = R[0]; print('segment lengths D/V: ' + ' '.join('%s %.1f/%.1f' % (n, dist(r['D'][a], r['D'][b]), dist(r['V'][a], r['V'][b])) for n, a, b in SEG if not n.endswith('_r')))
print('shoulder width D %.1f V %.1f | hip width D %.1f V %.1f | pelvis h D %.1f V %.1f | shoulder h D %.1f V %.1f' % (dist(r['D']['upperarm_l'], r['D']['upperarm_r']), dist(r['V']['upperarm_l'], r['V']['upperarm_r']), dist(r['D']['thigh_l'], r['D']['thigh_r']), dist(r['V']['thigh_l'], r['V']['thigh_r']), r['D']['pelvis'][2] - r['D']['root'][2], r['V']['pelvis'][2] - r['D']['root'][2], r['D']['upperarm_l'][2] - r['D']['root'][2], r['V']['upperarm_l'][2] - r['D']['root'][2]))
print('%-12s %s' % ('state mean/max deg', ' '.join('%-11s' % s[0] for s in SEG)))
for s, g in G.items(): print('%-12s %s' % (s, ' '.join('%4.1f/%-5.1f ' % (sum(v) / len(v), max(v)) for v in g.values())))

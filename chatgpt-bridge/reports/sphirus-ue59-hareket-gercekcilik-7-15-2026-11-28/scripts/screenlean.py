# screenlean.py <label>...: screen-space lean of the visible body in the gameplay camera (cam = [x,y,z,pitch,yaw], fov horizontal, 16:9).
# body axis = feet-mid -> pelvis -> head (v_* world points); perspective part = the same for a perfectly vertical line at the pelvis.
# angle + = top of the figure to the screen RIGHT.
import json, math, sys
R = 'C:/Users/berat/Documents/Unreal Projects/sphirus_UE59/Saved/Codex/Grip_20261106/rec/'
def proj(c, fov, p):
    x, y, z = p[0] - c[0], p[1] - c[1], p[2] - c[2]; yw, pt = math.radians(c[4]), math.radians(c[3])
    f = (math.cos(yw) * x + math.sin(yw) * y); rgt = (-math.sin(yw) * x + math.cos(yw) * y)
    fw = f * math.cos(pt) + z * math.sin(pt); up = -f * math.sin(pt) + z * math.cos(pt)
    k = 1.0 / math.tan(math.radians(fov) / 2); return (k * rgt / fw, k * up / fw)
def ang(a, b): return math.degrees(math.atan2(b[0] - a[0], b[1] - a[1]))
def gait(sp): return 'walk' if sp < 220 else 'jog' if sp < 450 else 'sprint'
for lab in sys.argv[1:]:
    rows = json.load(open(R + lab + '.json'))['rows']; A = {}
    for r in rows:
        sp = math.hypot(r['vx'], r['vy'])
        if sp < 150 or r['t'] < 3 or abs(r['vy']) > 3: continue
        c = r['cam']; fov = r.get('fov', 66.0); fm = [(r['v_foot_l'][k] + r['v_foot_r'][k]) / 2 for k in range(3)]
        P, H, F = proj(c, fov, r['v_pelvis']), proj(c, fov, r['v_head']), proj(c, fov, fm)
        V = proj(c, fov, [r['v_pelvis'][0], r['v_pelvis'][1], r['v_pelvis'][2] + 60])
        a = A.setdefault(gait(sp), {'body': [], 'up': [], 'persp': [], 'scrx': [], 'off': []})
        a['body'].append(ang(F, H)); a['up'].append(ang(P, H)); a['persp'].append(ang(P, V)); a['scrx'].append(P[0])
        a['off'].append(math.degrees(math.atan2(r['y'] - c[1], r['x'] - c[0])) - c[4])
    for g, a in A.items():
        n = len(a['body']); m = lambda k: sum(a[k]) / n
        print('%-9s %-6s n%3d | screen lean feet->head %+5.2f pelvis->head %+5.2f | perspective-only %+5.2f | pelvis screen x %+5.2f (-1..1) | view off-axis %+5.1f deg' % (lab, g, n, m('body'), m('up'), m('persp'), m('scrx'), m('off')))

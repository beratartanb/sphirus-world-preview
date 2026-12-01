# a_loco.py <label> [every]: locomotion timeline: speed, capsule height over the floor, MM database, driver feet/pelvis relative to the capsule bottom,
# visible-vs-driver errors. Jump summary: apex of the capsule, apex of the driver feet / pelvis (visual) and the pose-baked extra.
import sys; sys.path.insert(0, r'C:\Users\berat\Documents\Unreal Projects\sphirus_UE59\Tools\Anatomy_20261201'); from an import *
import math
R = rec(sys.argv[1]); ev = int(sys.argv[2]) if len(sys.argv) > 2 else 4; z0 = R[0]['c'][2] - R[0]['hh']; t0 = R[0]['t']; pdb = None
air = []
for i, r in enumerate(R):
    bot = r['c'][2] - r['hh']; db = str(r.get('a', {}).get('CurrentSelectedDatabase', '')).replace('PSD_Sph_', '').replace('PSD_', '')
    lowf = min(r['D']['foot_l'][2], r['D']['foot_r'][2]) - bot; pel = r['D']['pelvis'][2] - bot
    if r['mode'] == 'MOVE_FALLING': air.append((r['t'] - t0, bot - z0, lowf, pel, min(r['V']['foot_l'][2], r['V']['foot_r'][2]) - z0))
    if i % ev == 0 or db != pdb:
        print('%6.2f v%4.0f capBottom%6.1f %s cr%d %-26s | D lowfoot-bottom %5.1f pelvis-bottom %5.1f | V-D hl %4.1f hr %4.1f fl %4.1f pel %4.1f | Vfeet over floor %5.1f %5.1f' % (
            r['t'] - t0, math.hypot(r['v'][0], r['v'][1]), bot - z0, r['mode'][5:9], r['cr'], db[:26], lowf, pel,
            dist(r['V']['hand_l'], r['D']['hand_l']), dist(r['V']['hand_r'], r['D']['hand_r']), dist(r['V']['foot_l'], r['D']['foot_l']), dist(r['V']['pelvis'], r['D']['pelvis']),
            r['V']['foot_l'][2] - z0, r['V']['foot_r'][2] - z0))
    pdb = db
if air:
    print('AIR frames %d: capsule apex %.1f cm | driver low foot above capsule bottom max %.1f (pose-baked hop) | pelvis-bottom %.1f..%.1f | visible low-foot apex over floor %.1f' % (
        len(air), max(a[1] for a in air), max(a[2] for a in air), min(a[3] for a in air), max(a[3] for a in air), max(a[4] for a in air)))

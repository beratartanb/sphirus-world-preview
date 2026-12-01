# zone_build.py: one root-motion montage per unique zone clip (ZDIR/Clips/AM_Z_<clip>), root motion enabled on the clip copy.
# Usage in execute_python: ZB_FROM, ZB_TO = 0, 30; exec(...); ZB  -> {clip: (len, dx, dy, dz, montage)}; batches (editor crash on long runs).
import unreal as u
P = u.Paths.project_dir() + 'Tools/AssetIntake_20261130/'
zs = {}; exec(compile(open(P + 'zone_spec.py', encoding='utf-8').read(), 'zone_spec', 'exec'), zs)
EA = u.EditorAssetLibrary; AL = u.AnimationLibrary; MD = zs['ZDIR'] + '/Clips'
clips = []
for z, (g, steps) in zs['Z'].items():
    for c, n in steps:
        if c not in clips: clips.append(c)
for z, gd in zs.get('GRID', {}).items():
    for c in [x for x, n in gd['steps']] + [gd['idle']] + gd['left'] + gd['right'] + gd['up'] + gd['down'] + gd['top'] + gd['bottom']:
        if c not in clips: clips.append(c)
def mname(c): return 'AM_Z_' + c.split('/')[-1].split('_', 1)[1]
ZB = {}
for c in clips[globals().get('ZB_FROM', 0):globals().get('ZB_TO', 9999)]:
    a = u.load_asset(c)
    if a is None: ZB[c.split('/')[-1]] = 'MISSING'; continue
    a.set_editor_property('enable_root_motion', True); a.set_editor_property('force_root_lock', False)
    L = a.get_play_length(); p0 = AL.get_bone_pose_for_time(a, 'root', 0.0, False).translation; p1 = AL.get_bone_pose_for_time(a, 'root', L, False).translation
    dst = MD + '/' + mname(c)
    if not EA.does_asset_exist(dst):
        f = u.AnimMontageFactory(); f.set_editor_property('source_animation', a)
        m = u.AssetToolsHelpers.get_asset_tools().create_asset(mname(c), MD, u.AnimMontage, f)
        for b in ('blend_in', 'blend_out'):
            bl = m.get_editor_property(b); bl.set_editor_property('blend_time', 0.15); m.set_editor_property(b, bl)
    ZB[c.split('/')[-1]] = (round(L, 2), round(p1.x - p0.x), round(p1.y - p0.y), round(p1.z - p0.z))

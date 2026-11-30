# prep_clips.py: GASP clip contract for pack clips (curves; loop clips: seam closure + ik bake + loop flag). Logs every step (crash locator).
import unreal as u
P = u.Paths.project_dir() + 'Tools/AssetIntake_20261130/'
sp = {}; exec(compile(open(P + 'pack_db_spec.py', encoding='utf-8').read(), 'spec', 'exec'), sp)
sd = {}; exec(compile(open(P + 'style_db.py', encoding='utf-8').read(), 'style_db', 'exec'), sd)
lg = {}; exec(compile(open(P + 'loco_g.py', encoding='utf-8').read(), 'loco_g', 'exec'), lg)
def all_clips():
    out = []
    for k, (s, clips, keys) in sp['SPEC'].items():
        out += [c for c in clips if c not in out]
    return out
def prep(paths, close=True):
    res = {}
    for c in paths:
        n = c.split('/')[-1]; u.log('PREP %s load' % n)
        a = u.load_asset(c); loop = c in sp['LOOPS']
        if loop and close:
            u.log('PREP %s seam' % n); lg['close_seam'](a)
            u.log('PREP %s ik' % n); lg['bake_ik'](a)
        u.log('PREP %s curves' % n); info = sd['curves'](a)
        a.set_editor_property('loop', loop); u.log('PREP %s done' % n)
        res[n] = (round(a.get_play_length(), 2), info['speed'], loop)
    return res

# w_save17.py (round 17: + c_cam17 Black Eye camera defaults; see below) - based on w_save13.py (write, gated): 2026-11-28 pass 13 save - camera composition (c_cam13: HeadX 0.40), then the pass-7 save path (w_save_p17:
# body wiring, c_p7_defaults incl. arm clearance / smoothing, finite ground yaw rate, jump montage off, ledge hands; BP edits made in memory
# by m_cafast13 / m_armtw13 / m_catw13 / m_casmooth13 / m_rotrate13(b) / m_jumpmont13 / m_ledgehands13(b)), plus the visible-body ABP
# (c_ledgeik13 hand TwoBoneIK) and AC_Sph_Camera.
import unreal as u
D = u.Paths.project_dir()
exec(open(D + 'Tools/UE59_20261126/c_cam13.py', encoding='utf8').read())
exec(open(D + 'Tools/UE59_20261129/c_cam17.py', encoding='utf8').read())
exec(open(D + 'Tools/UE59_20261126/c_acm15.py', encoding='utf8').read())
exec(open(D + 'Tools/UE59_20261126/w_save_p17.py', encoding='utf8').read())
for p in ('/Game/Sphirus/Player/GASP/ABP_Sph_Body_GASP', '/Game/Sphirus/Player/Camera/AC_Sph_Camera'):
    a = u.load_asset(p); u.BlueprintEditorLibrary.compile_blueprint(a)
    print('SAVE17', p.split('/')[-1], u.EditorAssetLibrary.save_loaded_asset(a, False))
print('SAVE17 DIRTY', [x.get_name() for x in u.EditorLoadingAndSavingUtils.get_dirty_content_packages()])

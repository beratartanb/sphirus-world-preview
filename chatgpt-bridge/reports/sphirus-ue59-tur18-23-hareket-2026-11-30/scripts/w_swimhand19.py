# w_swimhand19.py (write, gated; project copies only): user 2026-11-29 "Yüzmede el biçimini yüzmeye uygun yap şuan parmaklar yamuk duruyor".
# The retargeted Unarmed swim clips carry wobbling, uneven finger curls (index 4-25 deg, middle 1-41 deg per stroke, r19g_fing0) and the
# body's relaxed open-hand overlay is a resting cascade (35-47 deg). Swimmer's hand: every finger joint of SphU_swimming_loop /
# SphU_in_water_idle set to the driver skeleton REFERENCE (straight, together) for all keys; thumb kept from reference too. The MetaHuman
# fingers follow through the RTG. Vendor sources untouched.
import unreal as u
assert not u.get_editor_subsystem(u.UnrealEditorSubsystem).get_game_world(), 'PIE running'
AP = u.AnimPoseExtensions; L = u.AnimationLibrary
FING = [f + '_' + j + '_' + s for s in ('l', 'r') for f in ('index', 'middle', 'ring', 'pinky', 'thumb') for j in ('01', '02', '03')]
for n in ('/Game/Sphirus/Player/Anim/Unarmed/SphU_swimming_loop', '/Game/Sphirus/Player/Anim/Unarmed/SphU_in_water_idle'):
    a = u.load_asset(n); sk = a.get_editor_property('skeleton'); ref = AP.get_reference_pose(sk)
    nk = L.get_num_keys(a) if hasattr(L, 'get_num_keys') else L.get_num_frames(a) + 1
    ctl = a.get_editor_property('controller'); done = 0
    for b in FING:
        try:
            t = AP.get_bone_pose(ref, b, u.AnimPoseSpaces.LOCAL)
        except Exception:
            continue
        ctl.set_bone_track_keys(b, [t.translation] * nk, [t.rotation] * nk, [u.Vector(1, 1, 1)] * nk); done += 1
    print('SWH19', n.split('/')[-1], 'keys', nk, 'fingers set', done, 'saved', u.EditorAssetLibrary.save_loaded_asset(a, False))

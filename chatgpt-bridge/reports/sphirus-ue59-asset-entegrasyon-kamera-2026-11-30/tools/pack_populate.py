# pack_populate.py: fill one X_* pack database through a full-length PoseSearchBranchIn notify (track 'SphX_<short>') on each SPEC clip.
# A clip may sit in two DBs (separate tracks). Foreign BranchIn notifies on the copies are nulled. Usage: DB_NAME='...'; exec(...); POP
import unreal as u
P = u.Paths.project_dir() + 'Tools/AssetIntake_20261130/'
sp = {}; exec(compile(open(P + 'pack_db_spec.py', encoding='utf-8').read(), 'spec', 'exec'), sp)
AL = u.AnimationLibrary
name = globals().get('DB_NAME'); db = u.load_asset(sp['DBDIR'] + '/' + name); assert db, name
ours = {sp['DBDIR'] + '/' + k for k in sp['SPEC']}
tr = 'SphX_' + name.replace('PSD_Sph_X_', '')
log = []
for c in sp['SPEC'][name][1]:
    a = u.load_asset(c); assert a, c
    for ev in list(AL.get_animation_notify_events(a)):
        try: s = ev.get_editor_property('notify_state_class')
        except Exception: s = None
        if s and s.get_class().get_name() == 'AnimNotifyState_PoseSearchBranchIn':
            d = s.get_editor_property('database')
            if d and d.get_path_name().split('.')[0] not in ours:
                log.append(('nulled', c.split('/')[-1], d.get_name())); s.set_editor_property('database', None)
    if tr in [str(t) for t in AL.get_animation_notify_track_names(a)]: AL.remove_animation_notify_track(a, tr)
    AL.add_animation_notify_track(a, tr)
    st = AL.add_animation_notify_state_event(a, tr, 0.0, float(a.get_play_length()), u.AnimNotifyState_PoseSearchBranchIn)
    st.set_editor_property('database', db)
POP = (name, db.get_num_animation_assets(), len(sp['SPEC'][name][1]), log)

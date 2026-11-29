import unreal as u
w = u.get_editor_subsystem(u.UnrealEditorSubsystem).get_editor_world()
for z in (40, 80, 120):
    for tgt in ((100, 2420), (-450, 2425), (0, 2300), (100, 2600)):
        h = u.SystemLibrary.capsule_trace_single(w, u.Vector(207, 2455, z), u.Vector(tgt[0], tgt[1], z), 30.0, 40.0, u.TraceTypeQuery.TRACE_TYPE_QUERY2, False, [], u.DrawDebugTrace.NONE, True)
        if h:
            t = h.to_tuple(); print('BLOCK', z, tgt, t[9].get_actor_label() if t[9] else None, t[10].get_name() if t[10] else None, round(t[4].x), round(t[4].y), round(t[4].z))
        else: print('BLOCK', z, tgt, 'clear')

import unreal as u
w = u.get_editor_subsystem(u.UnrealEditorSubsystem).get_editor_world(); rows = []
for y in range(-1200, 6200, 300):
    line = []
    for x in range(-3600, 3700, 300):
        h = u.SystemLibrary.line_trace_single(w, u.Vector(x, y, 3000), u.Vector(x, y, -1500), u.TraceTypeQuery.TRACE_TYPE_QUERY1, False, [], u.DrawDebugTrace.NONE, True)
        hit = h[0] if isinstance(h, tuple) else h
        t = hit.to_tuple() if hasattr(hit, 'to_tuple') else None
        z = t[4].z if t and t[0] else None
        a = t[9] if t else None
        line.append('%5s' % ('W' if (z is not None and z <= -95) else ('.' if z is None else int(z))))
    rows.append('%5d ' % y + ''.join(line))
open(u.Paths.convert_relative_path_to_full(u.Paths.project_saved_dir()) + 'UE59Work/r17/hmap.txt', 'w').write('x from -3600 step 300\n' + '\n'.join(rows))
print('HMAP ok')

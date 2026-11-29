# cw_cover.py (read-only): landscape points below the water line (-100) inside the old pond plane but outside the new Calysto lake spline.
import unreal as u
W = u.get_editor_subsystem(u.UnrealEditorSubsystem).get_editor_world()
a = [x for x in u.GameplayStatics.get_all_actors_of_class(W, u.Actor) if x.get_actor_label() == 'EX_Pond_CalystoLake'][0]
sp = a.get_components_by_class(u.SplineComponent)[0]; n = 360
poly = [sp.get_location_at_distance_along_spline(sp.get_spline_length() * i / n, u.SplineCoordinateSpace.WORLD) for i in range(n)]
def inside(x, y):
    c = False; j = n - 1
    for i in range(n):
        xi, yi, xj, yj = poly[i].x, poly[i].y, poly[j].x, poly[j].y
        if ((yi > y) != (yj > y)) and (x < (xj - xi) * (y - yi) / (yj - yi + 1e-9) + xi): c = not c
        j = i
    return c
out = []; tot = 0
for x in range(-4600, 3351, 150):
    for y in range(1900, 8251, 150):
        h = u.SystemLibrary.line_trace_single(W, u.Vector(x, y, 800), u.Vector(x, y, -800), u.TraceTypeQuery.TRACE_TYPE_QUERY1, False, [], u.DrawDebugTrace.NONE, True)
        if not h: continue
        t = h.to_tuple()
        if t[9] and 'Landscape' in t[9].get_class().get_name() and t[4].z < -101:
            tot += 1
            if not inside(x, y): out.append((x, y, round(t[4].z)))
print('CWCOVER below-water pts', tot, 'outside lake', len(out), out[:40])

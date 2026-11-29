# gs_fix17b.py (editor world, in memory): GravityScatter HISM post-pass v2 - NoCollision, folder, ground-contact audit by the instance's
# world bounds (8 rotated corners): remove if the lowest corner floats > 4 cm above the landscape or the highest corner is below it.
import unreal as u, json
w = u.get_editor_subsystem(u.UnrealEditorSubsystem).get_editor_world()
def gz(x, y, z):
    h = u.SystemLibrary.line_trace_single(w, u.Vector(x, y, z + 300), u.Vector(x, y, z - 300), u.TraceTypeQuery.TRACE_TYPE_QUERY1, False, [], u.DrawDebugTrace.NONE, True)
    if not h: return None
    t = h.to_tuple(); return t[4].z if t[9] and 'Landscape' in t[9].get_class().get_name() else None
st = {'actors': 0, 'inst': 0, 'removed': 0, 'bottom': [], 'per': {}}
for a in u.GameplayStatics.get_all_actors_of_class(w, u.Actor):
    if not a.get_actor_label().startswith('GravityScatter_HISM_'): continue
    st['actors'] += 1; a.set_folder_path('GravityScatter_R17')
    for c in a.get_components_by_class(u.HierarchicalInstancedStaticMeshComponent):
        c.set_collision_enabled(u.CollisionEnabled.NO_COLLISION); c.set_editor_property('can_character_step_up_on', u.CanBeCharacterBase.ECB_NO)
        bb = c.static_mesh.get_bounding_box(); C = [u.Vector(x, y, z) for x in (bb.min.x, bb.max.x) for y in (bb.min.y, bb.max.y) for z in (bb.min.z, bb.max.z)]
        bad = []
        for i in range(c.get_instance_count()):
            t = c.get_instance_transform(i, True); ws = [t.transform_location(p) for p in C]
            lo = min(p.z for p in ws); hi = max(p.z for p in ws); p = t.translation; g = gz(p.x, p.y, p.z)
            if g is None: continue
            st['bottom'].append(round(lo - g, 1))
            if lo - g > 4.0 or hi < g: bad.append(i)
        if bad: c.remove_instances(bad); st['removed'] += len(bad)
        st['inst'] += c.get_instance_count(); m = c.static_mesh.get_name(); st['per'][m] = st['per'].get(m, 0) + c.get_instance_count()
d = sorted(st.pop('bottom')); st['bottom_p10_p50_p90'] = [d[len(d) // 10], d[len(d) // 2], d[9 * len(d) // 10]] if d else None
print('GSFIX17B', json.dumps(st))

# gs_fix17.py (editor world, in memory): GravityScatter HISM post-pass - NoCollision (no camera / foot snags), ground-contact audit
# (instance origin vs landscape below), remove instances floating > 6 cm or sunk > 8 cm; label folder GravityScatter_R17.
import unreal as u, json
w = u.get_editor_subsystem(u.UnrealEditorSubsystem).get_editor_world()
def gz(x, y, z):
    h = u.SystemLibrary.line_trace_single(w, u.Vector(x, y, z + 300), u.Vector(x, y, z - 300), u.TraceTypeQuery.TRACE_TYPE_QUERY1, False, [], u.DrawDebugTrace.NONE, True)
    if not h: return None
    t = h.to_tuple(); return t[4].z if t[9] and 'Landscape' in t[9].get_class().get_name() else None
st = {'actors': 0, 'inst': 0, 'removed': 0, 'd': []}
for a in u.GameplayStatics.get_all_actors_of_class(w, u.Actor):
    if not a.get_actor_label().startswith('GravityScatter_HISM_'): continue
    st['actors'] += 1; a.set_folder_path('GravityScatter_R17')
    for c in a.get_components_by_class(u.HierarchicalInstancedStaticMeshComponent):
        c.set_collision_enabled(u.CollisionEnabled.NO_COLLISION); c.set_editor_property('can_character_step_up_on', u.CanBeCharacterBase.ECB_NO)
        bad = []
        for i in range(c.get_instance_count()):
            t = c.get_instance_transform(i, True); p = t.translation; g = gz(p.x, p.y, p.z)
            if g is None: continue
            d = p.z - g; st['d'].append(round(d, 1))
            if d > 6.0 or d < -8.0: bad.append(i)
        if bad: c.remove_instances(bad); st['removed'] += len(bad)
        st['inst'] += c.get_instance_count()
d = sorted(st.pop('d')); st['delta_p10_p50_p90'] = [d[len(d) // 10], d[len(d) // 2], d[9 * len(d) // 10]] if d else None
print('GSFIX17', json.dumps(st))

import unreal as u
W = u.get_editor_subsystem(u.UnrealEditorSubsystem).get_editor_world()
a = [x for x in u.GameplayStatics.get_all_actors_of_class(W, u.Actor) if x.get_actor_label() == 'EX_Pond_CalystoLake'][0]
d = a.get_components_by_class(u.DynamicMeshComponent)[0]; m = d.get_dynamic_mesh(); Q = u.GeometryScript_MeshQueries
n = m.get_triangle_count(); up = []; dn = []; side = []
for t in range(n):
    r = Q.get_triangle_face_normal(m, t); v = r[0] if isinstance(r, tuple) else r
    (up if v.z > 0.7 else dn if v.z < -0.7 else side).append(t)
print('CWTOP n', n, 'up', len(up), 'down', len(dn), 'side', len(side))
mode = open(u.Paths.project_saved_dir() + 'UE59Work/r17/cw_keep.txt').read().strip()
dele = dn + side if mode == 'up' else up + side
if dele:
    il = u.GeometryScriptIndexList() if hasattr(u, 'GeometryScriptIndexList') else None
    r = u.GeometryScript_MeshEdits.delete_triangles_from_mesh(m, u.GeometryScript_MeshSelection.convert_index_array_to_mesh_selection(m, dele, u.GeometryScriptMeshSelectionType.TRIANGLES) and None or None, None) if False else None
    sel = u.GeometryScript_MeshSelection.convert_index_array_to_mesh_selection(m, dele, u.GeometryScriptMeshSelectionType.TRIANGLES)
    sel = sel[1] if isinstance(sel, tuple) else sel
    u.GeometryScript_MeshEdits.delete_selected_triangles_from_mesh(m, sel, True)
print('CWTOP after', m.get_triangle_count(), 'kept', mode)

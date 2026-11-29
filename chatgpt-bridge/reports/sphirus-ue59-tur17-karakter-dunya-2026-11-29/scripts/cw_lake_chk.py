import unreal as u, json
W = u.get_editor_subsystem(u.UnrealEditorSubsystem).get_editor_world()
a = [x for x in u.GameplayStatics.get_all_actors_of_class(W, u.Actor) if x.get_actor_label() == 'EX_Pond_CalystoLake'][0]
ca = a.get_components_by_class(u.ChildActorComponent)[0].get_editor_property('child_actor')
print('CWCHK child', ca.get_class().get_name(), [m for m in dir(ca) if 'rebuild' in m.lower() or 'generat' in m.lower()][:20])
def tri(): return [d.get_dynamic_mesh().get_triangle_count() for d in a.get_components_by_class(u.DynamicMeshComponent)]
print('CWCHK tri before', tri())
for m in ('mark_for_mesh_rebuild', 'rebuild_generated_mesh'):
    if hasattr(ca, m):
        try: getattr(ca, m)(True) if m == 'mark_for_mesh_rebuild' else getattr(ca, m)(a.get_components_by_class(u.DynamicMeshComponent)[0].get_dynamic_mesh()); print('CWCHK called', m)
        except Exception as e: print('CWCHK', m, 'ERR', str(e)[:200])
print('CWCHK tri after', tri(), [d.get_material(0).get_name() if d.get_material(0) else None for d in a.get_components_by_class(u.DynamicMeshComponent)])
sp = a.get_components_by_class(u.SplineComponent)[0]; print('CWCHK spline n', sp.get_number_of_spline_points(), 'closed', sp.is_closed_loop(), 'p0', sp.get_location_at_spline_point(0, u.SplineCoordinateSpace.WORLD))
for c in ca.get_components_by_class(u.PrimitiveComponent): print('CWCHK childcomp', c.get_class().get_name(), c.get_name()); break
print('CWCHK nchild', len(ca.get_components_by_class(u.SplineMeshComponent)))

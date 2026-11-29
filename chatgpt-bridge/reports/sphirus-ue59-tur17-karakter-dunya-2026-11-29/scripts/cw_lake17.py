# cw_lake17.py (editor world + one new asset, in memory; saved later through manifest233): round 17 user request 2026-11-29
# "calysto water'i da göle kur". Calysto World's lake system on the house pond:
#  - new project-owned MI /Game/Sphirus/World/Water/MI_Sph_PondCalystoLake (parent Calysto M_Lake, vendor untouched), calm woodland pond;
#  - BP_LakeSpline 'EX_Pond_CalystoLake' at water level z -100, closed spline traced along the real shoreline (ring march from the pond
#    centre until the landscape rises above the water, pushed 150 cm under the bank), Calysto CUE_CalmRiver lake audio;
#  - Calysto PCG detail/vegetation (demo jungle data) cleared + PCG deactivated; lake mesh NoCollision (gameplay unchanged);
#  - old EX_Pond_CalmSurface plane hidden (visual only; its collision stays) - reversible.
import unreal as u, math, json
W = u.get_editor_subsystem(u.UnrealEditorSubsystem).get_editor_world(); cls = u.load_asset('/Game/Calysto/World/Blueprint/Utility/BP_LakeSpline').generated_class(); WL = -100.0; C = u.Vector(-650.0, 5050.0, WL)
at = u.AssetToolsHelpers.get_asset_tools(); MP = '/Game/Sphirus/World/Water/MI_Sph_PondCalystoLake'
mi = u.load_asset(MP) if u.EditorAssetLibrary.does_asset_exist(MP) else at.create_asset('MI_Sph_PondCalystoLake', '/Game/Sphirus/World/Water', u.MaterialInstanceConstant, u.MaterialInstanceConstantFactoryNew())
L = u.MaterialEditingLibrary
L.set_material_instance_parent(mi, u.load_asset('/Game/Calysto/World/Material/Water/M_Lake'))
for k, v in (('Specular', 0.3), ('Roughness', 0.1), ('Murkiness', 3.0), ('Edge Distance', 120.0), ('Close UV Scale 1', 300.0), ('Close UV Scale 2', 520.0),
             ('Far UV Scale 1', 1800.0), ('Far UV Scale 2', 3200.0), ('Far Range', 2500.0), ('Far Offset', 800.0)):
    L.set_material_instance_scalar_parameter_value(mi, k, v)
L.set_material_instance_vector_parameter_value(mi, 'Absorption', u.LinearColor(0.18, 0.28, 0.55, 1.0)); L.update_material_instance(mi)
def land(x, y):
    h = u.SystemLibrary.line_trace_single(W, u.Vector(x, y, 600), u.Vector(x, y, -600), u.TraceTypeQuery.TRACE_TYPE_QUERY1, False, [], u.DrawDebugTrace.NONE, True)
    if not h: return None
    t = h.to_tuple(); return t[4].z if t[9] and 'Landscape' in t[9].get_class().get_name() else None
pts = []; raw = []
for k in range(36):
    ang = math.radians(k * 10.0); dx, dy = math.cos(ang), math.sin(ang); r = 300.0; hit = None
    while r < 5200.0:
        x, y = C.x + dx * r, C.y + dy * r
        if abs(x - C.x) > 4000 or abs(y - C.y) > 3200: break     # old plane extent
        z = land(x, y)
        if z is not None and z > WL + 2.0: hit = r; break
        r += 40.0
    rr = (hit if hit else r) + 150.0; raw.append(round(hit or -r))
    pts.append(u.Vector(C.x + dx * rr, C.y + dy * rr, WL))
def T(f, *aa):
    try: return f(*aa)
    except RuntimeError as e: print('CWLAKE bp-warning', str(e)[:140]); return None
old = [a for a in u.GameplayStatics.get_all_actors_of_class(W, cls) if (a.get_actor_location() - C).length() < 50.0]
for a in old: a.destroy_actor()
u.get_editor_subsystem(u.LevelEditorSubsystem).set_current_level_by_name('L_GR_SphirusHouse')
T(u.get_editor_subsystem(u.EditorActorSubsystem).spawn_actor_from_class, cls, C, u.Rotator(0, 0, 0))
a = [x for x in u.GameplayStatics.get_all_actors_of_class(W, cls) if (x.get_actor_location() - C).length() < 50.0][0]; a.set_actor_label('EX_Pond_CalystoLake'); a.set_folder_path('EX_Water')
for n in ('Detail', 'DetailCenter', 'Vegetation', 'VegetationCenter', 'AttachedDetails'):
    T(a.set_editor_property, n, None)
for c in a.get_components_by_class(u.PCGComponent):
    try: c.cleanup(True)
    except Exception: pass
    c.set_editor_property('activated', False)
sp = a.get_components_by_class(u.SplineComponent)[0]
T(sp.set_spline_points, pts, u.SplineCoordinateSpace.WORLD, True); T(sp.set_closed_loop, True, True)
for i in range(len(pts)): T(sp.set_spline_point_type, i, u.SplinePointType.CURVE, True)
T(a.rerun_construction_scripts) if hasattr(a, 'rerun_construction_scripts') else None
T(a.set_editor_property, 'WaterOffset', 0.0)
T(a.set_editor_property, 'Water Material', mi)
T(a.set_editor_property, 'Lake Audio Max Distance', 3500.0)
T(a.set_editor_property, 'WaterMeshScale', 1.0)   # notifying writes re-run the construction script (lake mesh rebuild)
for dm in a.get_components_by_class(u.DynamicMeshComponent):
    dm.set_collision_enabled(u.CollisionEnabled.NO_COLLISION)
ch = [c for c in a.get_components_by_class(u.ChildActorComponent)]
info = {'raw_shore_r': raw, 'child': [c.get_editor_property('child_actor').get_class().get_name() if c.get_editor_property('child_actor') else None for c in ch]}
for c in ch:
    ca = c.get_editor_property('child_actor')
    if ca:
        for dm in ca.get_components_by_class(u.PrimitiveComponent): dm.set_collision_enabled(u.CollisionEnabled.NO_COLLISION)
o, e = a.get_actor_bounds(False); info['bounds'] = [round(o.x), round(o.y), round(o.z), round(e.x), round(e.y), round(e.z)]
dms = a.get_components_by_class(u.DynamicMeshComponent)
info['dm'] = [(d.get_name(), d.get_dynamic_mesh().get_triangle_count() if d.get_dynamic_mesh() else None, d.get_material(0).get_name() if d.get_material(0) else None, str(d.get_dynamic_mesh().get_editor_property('mesh_bounds') if False else '')) for d in dms] if dms else None
pond = [x for x in u.GameplayStatics.get_all_actors_of_class(W, u.Actor) if x.get_actor_label() == 'EX_Pond_CalmSurface'][0]
pond.static_mesh_component.set_visibility(False, True); pond.set_actor_hidden_in_game(True); info['old_plane_collision'] = str(pond.static_mesh_component.get_collision_enabled())
print('CWLAKE17', json.dumps(info, default=str))

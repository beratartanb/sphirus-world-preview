# gs_scatter17.py (editor world, in memory; map saved later through manifest233): round 17 P6 GravityScatter natural detail.
# GravityScatter mode must be active (it steps editor-world Chaos physics). Spawns physics drops via UGravityScatterSubsystem.
# SpawnSingleObject at landscape-only ground points in 6 zones (lake shore, route edges, backyard, step bases, fence base, woodpiles);
# objects settle, then the subsystem converts them to HISM (collision removed, cull distance). bAutoGenerateCollision is OFF so no
# vendor mesh BodySetup is touched (all chosen meshes already have simple collision).
import unreal as u, random, math, json
import os
CFG = json.load(open(u.Paths.convert_relative_path_to_full(u.Paths.project_saved_dir()) + 'UE59Work/r17/gs_cfg.json')) if os.path.exists(u.Paths.convert_relative_path_to_full(u.Paths.project_saved_dir()) + 'UE59Work/r17/gs_cfg.json') else {}
random.seed(CFG.get('seed', 17))
w = u.get_editor_subsystem(u.UnrealEditorSubsystem).get_editor_world()
les = u.get_editor_subsystem(u.LevelEditorSubsystem)
print('CURLEVEL before', les.get_current_level().get_outer().get_name() if les.get_current_level() else None)
les.set_current_level_by_name('L_GR_SphirusHouse'); print('CURLEVEL', les.get_current_level().get_outer().get_name())
def ground(x, y, zc=300.0):
    hit = u.SystemLibrary.line_trace_single(w, u.Vector(x, y, zc + 900), u.Vector(x, y, zc - 900), u.TraceTypeQuery.TRACE_TYPE_QUERY1, False, [], u.DrawDebugTrace.NONE, True)
    if not hit: return None
    t = hit.to_tuple(); a = t[9]; n = t[7]; p = t[4]
    if not a or 'Landscape' not in a.get_class().get_name(): return None
    if n.z < 0.82: return None   # slope > ~35 deg
    return p
R = '/Game/Fishermans_Cabin/Meshes/Small_Rocks/SM_Small_Rocks_0%d'; ST = '/Game/Fishermans_Cabin/Meshes/Sticks/SM_Sticks_0%d'
TW = '/Game/PN_coniferBushes_I/Meshes/Props/%s_GroundTwig_0%d'; WC = '/Game/Fishermans_Cabin/Meshes/Small_Particles/SM_Particles_Woodchip_0%d'
ROCKS = [(R % i, 1.0, 0.6, 1.5) for i in range(1, 6)]; FLAT = [('/Game/OakForestEnv/Meshes/ScanAssets/SM_Stones_3', 0.6, 0.5, 0.9)]
STICKS = [(ST % i, 1.0, 0.9, 1.35) for i in range(1, 7)]; TWIGS = [(TW % (s, i), 0.8, 0.55, 0.95) for s in ('Pine', 'Spruce') for i in range(1, 5)]
CHIPS = [(WC % i, 1.0, CFG.get('chip_lo', 4.0), CFG.get('chip_hi', 7.0)) for i in range(1, 6)]
ZONES = {'shore': ROCKS + FLAT + STICKS[:2], 'path': TWIGS + STICKS + ROCKS[:3], 'backyard': TWIGS + STICKS + ROCKS, 'steps': ROCKS + STICKS[:3], 'fence': TWIGS[:4] + ROCKS[:2], 'woodpile': CHIPS * 3 + STICKS}
pts = {k: [] for k in ZONES}
# lake shore: per x, march north until the landscape drops below the water line (-96), shore = last dry point
for x in range(-1400, 901, 140):
    prev = None
    for y in range(2450, 3600, 15):
        g = ground(x, y, 0.0)
        if g is None or g.z < -96.0:
            if prev is not None:
                for _ in range(random.choice((2, 3))):
                    q = ground(x + random.uniform(-55, 55), prev.y - random.uniform(10, 120), 0.0)
                    if q is not None and q.z > -96.0: pts['shore'].append(q)
            break
        prev = g
# route edges
WP = [(830, 120), (835, -60), (1000, -280), (1450, -250), (1700, -140), (1745, 40), (1760, 500), (1780, 1150), (1650, 1750), (1300, 2300), (500, 2550), (-500, 2550)]
for (x0, y0), (x1, y1) in zip(WP, WP[1:]):
    L = math.hypot(x1 - x0, y1 - y0); nx, ny = -(y1 - y0) / L, (x1 - x0) / L; s = 0.0
    while s < L:
        for side in (-1, 1):
            if random.random() < 0.7:
                o = side * random.uniform(115, 175); f = s / L
                q = ground(x0 + (x1 - x0) * f + nx * o, y0 + (y1 - y0) * f + ny * o)
                if q is not None: pts['path'].append(q)
        s += 220.0
for _ in range(18):
    q = ground(random.uniform(1100, 2250), random.uniform(-950, -350))
    if q is not None: pts['backyard'].append(q)
for sx, sy in ((880, -115), (925, -205), (985, -300), (1055, -390), (1135, -470), (1700, -140), (1745, 40)):
    for _ in range(2):
        a = random.uniform(0, 2 * math.pi); r = random.uniform(55, 80); q = ground(sx + r * math.cos(a), sy + r * math.sin(a))
        if q is not None: pts['steps'].append(q)
for fy in (-835, -770, -705, -640, -580):
    q = ground(random.uniform(2318, 2338), fy + random.uniform(-20, 20))
    if q is not None: pts['fence'].append(q)
for cx, cy in ((1455, 1257), (2300, -765)):
    for _ in range(CFG.get('wood_n', 14)):
        a = random.uniform(0, 2 * math.pi); r = random.uniform(40, 130); q = ground(cx + r * math.cos(a), cy + r * math.sin(a))
        if q is not None: pts['woodpile'].append(q)
ss = u.get_editor_subsystem(u.GravityScatterSubsystem)
st = u.new_object(u.GravityScatterSettings)
for k, v in (('drop_height', 30.0), ('random_rotation', True), ('random_rotation_range', u.Rotator(20.0, 180.0, 20.0)), ('random_scale', False),
             ('auto_generate_collision', False), ('auto_convert_to_hism', True), ('group_by_mesh', True), ('remove_collision_on_convert', True),
             ('enable_cull_distance', True), ('start_cull_distance', 2500.0), ('end_cull_distance', 4500.0), ('max_simulation_time', 25.0),
             ('collision_avoidance', True), ('min_object_spacing', 6.0), ('initial_spin', True), ('max_initial_spin', 60.0), ('linear_damping', 0.4), ('angular_damping', 1.2)):
    try: st.set_editor_property(k, v)
    except Exception as e: print('SETERR', k, e)
def lib(entries):
    out = []
    for p, wt, lo, hi in entries:
        e = u.ScatterMeshEntry(); e.set_editor_property('mesh', u.load_asset(p)); e.set_editor_property('enabled', True); e.set_editor_property('spawn_density', wt)
        e.set_editor_property('override_scale', True); e.set_editor_property('min_scale', lo); e.set_editor_property('max_scale', hi); e.set_editor_property('random_yaw_only', False)
        out.append(e)
    return out
n = 0; summary = {}
for z, ent in ZONES.items():
    st.set_editor_property('mesh_library', lib(ent))
    if z not in CFG.get('zones', list(ZONES)): continue
    sel = [q for q in pts[z] if random.random() < CFG.get('frac', {}).get(z, 1.0)]
    pts[z] = sel
    for q in sel:
        ss.spawn_single_object(q, 1.0, 0.0, st); n += 1
    summary[z] = len(pts[z])
ss.stop_painting()
print('GSSCATTER17 spawned', n, summary, 'pending', ss.get_pending_object_count(), 'scattering', ss.is_scattering())
open(u.Paths.convert_relative_path_to_full(u.Paths.project_saved_dir()) + 'UE59Work/r17/gs_points.json', 'w').write(json.dumps({z: [[round(p.x), round(p.y), round(p.z)] for p in v] for z, v in pts.items()}))

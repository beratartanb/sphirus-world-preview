# lab_refit.py (in the OPEN lab level): move the chain-zone props of lab_build.py to the simulated body path (anat/lab_sim.json: join fixes + end
# fixes included). In place: existing actors keep their materials; missing ones are spawned, obsolete Pad_/Top_/Obs_ are deleted. Ladders get rungs.
import unreal as u, json, math
P = u.Paths.project_dir() + 'Tools/AssetIntake_20261130/'
zs = {}; exec(compile(open(P + 'zone_spec.py', encoding='utf-8').read(), 'zone_spec', 'exec'), zs)
SIM = json.load(open(u.Paths.project_saved_dir() + 'UE59Work/anat/lab_sim.json'))
EAS = u.get_editor_subsystem(u.EditorActorSubsystem); Z0 = -20000.0; CUBE = u.load_asset('/Engine/BasicShapes/Cube'); CYL = u.load_asset('/Engine/BasicShapes/Cylinder'); LAB = 'TravLab'
gray = u.load_asset('/Engine/EngineMaterials/DefaultMaterial')
A = {a.get_actor_label(): a for a in EAS.get_all_level_actors() if str(a.get_folder_path()) == LAB}; touched = set(); NEW = [0]
def box(name, c, size, mesh=None):
    a = A.get(name)
    if a is None:
        a = EAS.spawn_actor_from_object(mesh or CUBE, u.Vector(*c), u.Rotator(0, 0, 0)); a.set_actor_label(name); a.set_folder_path(LAB)
        a.get_editor_property('static_mesh_component').set_material(0, gray); NEW[0] += 1
    a.set_actor_location(u.Vector(*c), False, False); a.set_actor_scale3d(u.Vector(size[0] / 100.0, size[1] / 100.0, size[2] / 100.0)); touched.add(name); return a
rows = ['apparatus', 'wall', 'obstacle', 'opening', 'ground']; cnt = {r: 0 for r in rows}; OUT = {}
for zn, (g, steps) in zs['Z'].items():
    i = cnt[g]; cnt[g] += 1
    x0 = rows.index(g) * 2600.0; y0 = (i - 7) * 1000.0
    s = SIM[zn]; dx, dy, dz, zmin, yaw = s['dx'], s['dy'], s['dz'], s['zmin'], s['yaw']
    H = max(0.0, -zmin); zt = Z0 + H; ze = H + dz
    loop = abs(dx) <= 110 and abs(dy) <= 110 and zmin < -50
    if loop: H = max(H, ze); zt = Z0 + H
    box('Pad_' + zn, (x0, y0, zt - 25 if H == 0 else Z0 + H / 2.0 - 0.5), (220, 220, 50 if H == 0 else H))
    if ze > 50 and not loop: box('Top_' + zn, (x0 + dx + 60 * math.cos(math.radians(yaw)), y0 + dy + 60 * math.sin(math.radians(yaw)), Z0 + ze / 2.0), (240, 300, ze))
    if zn.startswith('Fence') or zn in ('Hurdle106', 'LazyVault', 'HoodSlide', 'RollVault', 'GateVault'):
        h = {'Fence91': 91, 'Fence91_Cat': 91, 'Fence91_SitSpin': 91, 'Fence130': 130, 'Fence345': 345, 'Fence345_SitSpin': 345, 'Hurdle106': 106, 'LazyVault': 90, 'HoodSlide': 100, 'RollVault': 100, 'GateVault': 150}[zn]
        box('Obs_' + zn, (x0 + min(250, dx / 2.0), y0 + dy / 2.0, Z0 + h / 2.0), (30, 260, h))
    if zn == 'StepUp100': box('Top_StepUp100', (x0 + 135, y0, Z0 + 51), (130, 300, 102))   # the clip steps up (feet 102 high at 70..200 cm) and down again
    if zn == 'Pole': box('Obs_Pole', (x0 + 123, y0, Z0 + 300), (20, 20, 600), CYL)
    if zn.startswith('Ladder'):
        top = max(420.0, H, ze)
        for sd in (-1, 1): box('Obs_%s_Rail%d' % (zn, sd), (x0 + 42, y0 + sd * 28, Z0 + (top + 110) / 2.0), (4, 4, top + 110))
        k = 0
        while 45.4 + 28.6 * k < top + 100:
            box('Obs_%s_Rung%02d' % (zn, k), (x0 + 42, y0, Z0 + 45.4 + 28.6 * k - 1.75), (4, 56, 3.5)); k += 1
    if zn.startswith('WallRun'): box('Obs_' + zn, (x0 + dx / 2.0, y0 + (-90 if zn.endswith('L') else 90), Z0 + 200), (dx, 20, 400))
    if zn == 'BalanceBeam': box('Obs_Beam', (x0 + dx / 2.0, y0, Z0 + 15), (dx + 100, 18, 30))
    if zn == 'BarSwing':
        for k in range(3): box('Obs_Bar%d' % k, (x0 + 60 + k * dx / 2.5, y0, Z0 + H + 230), (8, 200, 8))
    if zn == 'ZipLine': box('Obs_Cable', (x0 + dx / 2.0, y0, Z0 + 230), (dx + 200, 3, 3))
    if zn.startswith('NarrowSpace') or zn.startswith('LedgeWalk'): box('Obs_' + zn + '_W', (x0 + dx / 2.0, y0 - 40, Z0 + 150), (dx + 150, 20, 300))
    if zn.startswith('Window') or zn.startswith('Door') or zn.startswith('Gate') or zn == 'Cabinet_Lift':
        wx = x0 + (60 if zn.startswith('Window_Climb') or zn.startswith('Door') or zn.startswith('Gate') or zn == 'Cabinet_Lift' else 150)
        top = 220 if zn.startswith('Door') or zn.startswith('Gate') else 200; sill = 0 if zn.startswith('Door') or zn.startswith('Gate') else 90
        for side in (-1, 1): box('Obs_%s_P%d' % (zn, side), (wx, y0 + side * 70, Z0 + top / 2.0), (20, 20, top))
        box('Obs_%s_L' % zn, (wx, y0, Z0 + top), (20, 160, 15))
        if sill: box('Obs_%s_S' % zn, (wx, y0, Z0 + sill / 2.0), (20, 160, sill))
    z = A.get('Zone_' + zn); assert z, zn
    z.set_actor_location(u.Vector(x0, y0, zt), False, False)
    st = []
    for c, n in steps: st += [u.load_asset(zs['ZDIR'] + '/Clips/AM_Z_' + c.split('/')[-1].split('_', 1)[1])] * n
    z.set_editor_property('Steps', st)   # chains follow zone_spec (recomposed 2026-12-01)
    l = A.get('Lbl_' + zn)
    if l: l.set_actor_location(u.Vector(x0 - 160, y0, zt + 140), False, False)
    OUT[zn] = (round(dx), round(dy), round(dz), round(H))
dead = [n for n in A if (n.startswith('Pad_') or n.startswith('Top_') or n.startswith('Obs_')) and n not in touched]
for n in dead: EAS.destroy_actor(A[n])
REFIT = (len(OUT), NEW[0], dead)

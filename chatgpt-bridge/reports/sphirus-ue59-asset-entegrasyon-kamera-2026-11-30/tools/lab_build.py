# lab_build.py: L_Sph_TraversalLab (z -20000, below the house world): floor, light, PlayerStart, one BP_Sph_TravZone per zone_spec entry
# NOTE unreal.Rotator positional order is (roll, pitch, yaw).
# (Steps = AM_Z_* chain), start pad (raised when the move ends lower), end platform where the move ends higher, text label.
# Zone faces +X: clip +Y (mesh forward) = world +X, clip +X = world -Y. Run in the OPEN lab level (LAB_STAGE 'level' then 'zones').
import unreal as u
P = u.Paths.project_dir() + 'Tools/AssetIntake_20261130/'
zs = {}; exec(compile(open(P + 'zone_spec.py', encoding='utf-8').read(), 'zone_spec', 'exec'), zs)
EAS = u.get_editor_subsystem(u.EditorActorSubsystem); AL = u.AnimationLibrary
Z0 = -20000.0; CUBE = u.load_asset('/Engine/BasicShapes/Cube'); CYL = u.load_asset('/Engine/BasicShapes/Cylinder')
LAB = 'TravLab'
def box(name, c, size, mesh=None):
    a = EAS.spawn_actor_from_object(mesh or CUBE, u.Vector(c[0], c[1], c[2]), u.Rotator(0, 0, 0))
    a.set_actor_scale3d(u.Vector(size[0] / 100.0, size[1] / 100.0, size[2] / 100.0)); a.set_actor_label(name); a.set_folder_path(LAB); return a
def label(txt, c, yaw=180.0):
    t = EAS.spawn_actor_from_class(u.TextRenderActor, u.Vector(*c), u.Rotator(0, 0, yaw)); r = t.get_editor_property('text_render')
    r.set_editor_property('text', txt); r.set_editor_property('world_size', 40.0); r.set_editor_property('horizontal_alignment', u.HorizTextAligment.EHTA_CENTER)
    t.set_actor_label('Lbl_' + txt); t.set_folder_path(LAB); return t
def mname(c): return zs['ZDIR'] + '/Clips/AM_Z_' + c.split('/')[-1].split('_', 1)[1]
def travel(steps):
    """Accumulated root travel in zone space (x fwd, y left->right as world), incl. root yaw (clips that turn the body). Returns x, y, z, zmin, yaw."""
    import math
    x = y = z = zmin = 0.0; yaw = 0.0
    for c, n in steps:
        a = u.load_asset(c); L = a.get_play_length(); r0 = AL.get_bone_pose_for_time(a, 'root', 0.0, False); r1 = AL.get_bone_pose_for_time(a, 'root', L, False)
        p0 = r0.translation; p1 = r1.translation; dyaw = r1.rotation.rotator().yaw - r0.rotation.rotator().yaw
        fx = p1.y - p0.y; fy = -(p1.x - p0.x)                      # clip-local -> zone-local (mesh +Y = forward)
        for _ in range(n):
            cy, sy = math.cos(math.radians(yaw)), math.sin(math.radians(yaw))
            x += fx * cy - fy * sy; y += fx * sy + fy * cy; z += p1.z - p0.z; zmin = min(zmin, z); yaw += dyaw
    return x, y, z, zmin, yaw
OUT = {}
stage = globals().get('LAB_STAGE', 'level')
if stage == 'play':      # persistent play map only: spawn, light (the content level streams into the house world, which has its own light)
    ps = EAS.spawn_actor_from_class(u.PlayerStart, u.Vector(-800, 0, Z0 + 100), u.Rotator(0, 0, 0)); ps.set_folder_path(LAB)
    sun = EAS.spawn_actor_from_class(u.DirectionalLight, u.Vector(0, 0, Z0 + 1500), u.Rotator(0, -50, 30)); sun.set_folder_path(LAB)
    sky = EAS.spawn_actor_from_class(u.SkyLight, u.Vector(0, 0, Z0 + 1500), u.Rotator(0, 0, 0)); sky.set_folder_path(LAB)
    atm = EAS.spawn_actor_from_class(u.SkyAtmosphere, u.Vector(0, 0, Z0), u.Rotator(0, 0, 0)); atm.set_folder_path(LAB)
    OUT['play'] = True
elif stage == 'level':
    box('Lab_Floor', (5000, 3000, Z0 - 50), (16000, 26000, 100))
    label('SPHIRUS TRAVERSAL LAB - stand on a pad, press Use (LMB / gamepad X)', (-600, 0, Z0 + 300), 180.0)
    OUT['level'] = True
else:
    rows = ['apparatus', 'wall', 'obstacle', 'opening', 'ground']; cnt = {r: 0 for r in rows}
    zcls = u.load_asset('/Game/Sphirus/Player/Traversal/Zones/BP_Sph_TravZone').generated_class()
    for zn, (g, steps) in zs['Z'].items():
        i = cnt[g]; cnt[g] += 1
        x0 = rows.index(g) * 2600.0; y0 = (i - 7) * 1000.0
        dx, dy, dz, zmin, yaw = travel(steps)
        H = max(0.0, -zmin)                        # start raised so the whole move (hangs, drops) stays above the lab floor
        zt = Z0 + H; ze = H + dz                   # end height above the floor
        loop = abs(dx) <= 110 and abs(dy) <= 110 and zmin < -50
        if loop: H = max(H, ze); zt = Z0 + H   # ends back over its own start pad: pad carries the end height
        box('Pad_' + zn, (x0, y0, zt - 25 if H == 0 else Z0 + H / 2.0 - 0.5), (220, 220, 50 if H == 0 else H))
        import math
        if ze > 50 and not loop: box('Top_' + zn, (x0 + dx + 60 * math.cos(math.radians(yaw)), y0 + dy + 60 * math.sin(math.radians(yaw)), Z0 + ze / 2.0), (240, 300, ze))
        if zn.startswith('Fence') or zn in ('Hurdle106', 'LazyVault', 'HoodSlide', 'RollVault', 'GateVault'):
            h = {'Fence91': 91, 'Fence91_Cat': 91, 'Fence91_SitSpin': 91, 'Fence130': 130, 'Fence345': 345, 'Fence345_SitSpin': 345, 'Hurdle106': 106,
                 'LazyVault': 90, 'HoodSlide': 100, 'RollVault': 100, 'GateVault': 150}[zn]
            box('Obs_' + zn, (x0 + min(250, dx / 2.0), y0 + dy / 2.0, Z0 + h / 2.0), (30, 260, h))
        if zn == 'Pole': box('Obs_Pole', (x0 + 85, y0, Z0 + 300), (20, 20, 600), CYL)
        if zn.startswith('Ladder'): box('Obs_' + zn, (x0 + 40, y0, Z0 + max(420, H) / 2.0), (10, 80, max(420, H)))
        if zn.startswith('WallRun'): box('Obs_' + zn, (x0 + dx / 2.0, y0 + (-90 if zn.endswith('L') else 90), Z0 + 200), (dx, 20, 400))
        if zn == 'BalanceBeam': box('Obs_Beam', (x0 + dx / 2.0, y0, Z0 + 15), (dx + 100, 18, 30))
        if zn == 'BarSwing':
            for k in range(3): box('Obs_Bar%d' % k, (x0 + 60 + k * dx / 2.5, y0, Z0 + 230), (8, 200, 8))
        if zn == 'ZipLine': box('Obs_Cable', (x0 + dx / 2.0, y0, Z0 + 230), (dx + 200, 3, 3))
        if zn.startswith('NarrowSpace') or zn.startswith('LedgeWalk'):
            box('Obs_' + zn + '_W', (x0 + dx / 2.0, y0 - 40, Z0 + 150), (dx + 150, 20, 300))
        if zn.startswith('Window') or zn.startswith('Door') or zn.startswith('Gate') or zn == 'Cabinet_Lift':
            wx = x0 + (60 if zn.startswith('Window_Climb') or zn.startswith('Door') or zn.startswith('Gate') or zn == 'Cabinet_Lift' else 150)
            top = 220 if zn.startswith('Door') or zn.startswith('Gate') else 200; sill = 0 if zn.startswith('Door') or zn.startswith('Gate') else 90
            for side in (-1, 1): box('Obs_%s_P%d' % (zn, side), (wx, y0 + side * 70, Z0 + top / 2.0), (20, 20, top))
            box('Obs_%s_L' % zn, (wx, y0, Z0 + top), (20, 160, 15))
            if sill: box('Obs_%s_S' % zn, (wx, y0, Z0 + sill / 2.0), (20, 160, sill))
        z = EAS.spawn_actor_from_class(zcls, u.Vector(x0, y0, zt), u.Rotator(0, 0, 0)); z.set_actor_label('Zone_' + zn); z.set_folder_path(LAB)
        st = []
        for c, n in steps: st += [u.load_asset(mname(c))] * n
        z.set_editor_property('Steps', st); z.set_editor_property('ZoneName', zn); z.set_editor_property('Radius', 200.0)
        label(zn, (x0 - 160, y0, zt + 140), 180.0)
        OUT[zn] = (round(dx), round(dy), round(dz), round(H), len(st), round(yaw))

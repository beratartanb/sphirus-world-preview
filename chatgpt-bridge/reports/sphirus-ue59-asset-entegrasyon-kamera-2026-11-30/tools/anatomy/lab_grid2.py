# lab_grid.py: input-driven grid zones (BP_Sph_TravZone Mode 1) in a 6th lab row at x = 14000 (floor + lights extended). Geometry from the
# clips' root travel: ledge = start block whose front face is where the hands hang, wall = climbable face + top, ladder = board + platform,
# pole = cylinder. NOTE unreal.Rotator(roll, pitch, yaw). Re-run safe (own folder TravLab_Grid).
import unreal as u
P = u.Paths.project_dir() + 'Tools/AssetIntake_20261130/'
zs = {}; exec(compile(open(P + 'zone_spec.py', encoding='utf-8').read(), 'zone_spec', 'exec'), zs)
EAS = u.get_editor_subsystem(u.EditorActorSubsystem); Z0 = -20000.0; F = 'TravLab_Grid'
for a in EAS.get_all_level_actors():
    if str(a.get_folder_path()) == F: EAS.destroy_actor(a)
CUBE = u.load_asset('/Engine/BasicShapes/Cube'); CYL = u.load_asset('/Engine/BasicShapes/Cylinder')
grid = u.load_asset('/Engine/EngineMaterials/WorldGridMaterial'); gray = u.load_asset('/Engine/EngineMaterials/DefaultMaterial')
def box(name, x, y, z, sx, sy, sz, mesh=None, mat=None):
    """axis-aligned box from min corner (x, y, z) and size; z absolute"""
    a = EAS.spawn_actor_from_object(mesh or CUBE, u.Vector(x + sx / 2.0, y + sy / 2.0, z + sz / 2.0), u.Rotator(0, 0, 0))
    a.set_actor_scale3d(u.Vector(sx / 100.0, sy / 100.0, sz / 100.0)); a.set_actor_label(name); a.set_folder_path(F)
    a.get_editor_property('static_mesh_component').set_material(0, mat or gray); return a
def label(txt, x, y, z):
    t = EAS.spawn_actor_from_class(u.TextRenderActor, u.Vector(x, y, z), u.Rotator(0, 0, 180)); r = t.get_editor_property('text_render')
    r.set_editor_property('text', txt); r.set_editor_property('world_size', 40.0); r.set_editor_property('horizontal_alignment', u.HorizTextAligment.EHTA_CENTER)
    t.set_actor_label('Lbl_' + txt); t.set_folder_path(F)
def mont(c): return u.load_asset(zs['ZDIR'] + '/Clips/AM_Z_' + c.split('/')[-1].split('_', 1)[1])
X = 14000.0
box('GridFloor', 13000, -6000, Z0 - 100, 3500, 12000, 100, mat=grid)
for y in (-4000.0, 0.0, 4000.0):
    l = EAS.spawn_actor_from_class(u.RectLight, u.Vector(X, y, Z0 + 1600), u.Rotator(0, -90, 0)); l.set_folder_path(F)
    c = l.get_editor_property('rect_light_component'); c.set_editor_property('intensity_units', u.LightUnits.CANDELAS); c.set_editor_property('intensity', 120000.0)
    c.set_editor_property('attenuation_radius', 6000.0); c.set_editor_property('source_width', 1200.0); c.set_editor_property('source_height', 1200.0)
    c.set_editor_property('barn_door_angle', 88.0); c.set_editor_property('cast_shadows', y == 0.0)
label('INPUT ZONES: Use (LMB / pad X) to enter, W/A/S/D or stick = move, top/bottom = exit, Q / pad Y = let go', X - 600, 0, Z0 + 320)
GEO = {   # zone: (start height above floor, boxes (name, x-from-zone, y-half-width, height-from-floor, depth)). Refit 2026-12-01 from lab_sim.py
          # (simulated hand / foot contacts of the continuous body path), not from root travel.
 'Grid_LedgeHang':  (262.0, [('Ledge', -250.0, 310.0, 262.0, 413.0)]),   # v2: face +163 (fingertips x 164), 262 high (toes were 2-4 cm in the floor at 228)            # face at +165: hang wrists at x 175, 37 cm under the top (lip below)
 'Grid_BracedHang': (132.0, [('From', -250.0, 360.0, 132.0, 288.0)]),   # v2: face +38 (toes), grip lip +38..+50 with its top 13 cm under the walk surface   # after the root-yaw fix she turns and hangs on the edge she stood on (wrists x 56, face +50)
 'Grid_WallClimb':  (0.0,   [('Wall', 50.0, 310.0, 443.0, 252.0)]),   # v2: fingertips x 45-46, driver knee x 46.5 (+5 skin)
 'Grid_Ladder':     (0.0,   [('Platform', 47.0, 150.0, 523.0, 255.0)]),
 'Grid_Pole':       (0.0,   []),
}
def ladder(zn, x, y0, top):
    # rails + rungs where the clip puts hands and feet: rung tops at 49.0 + 28.6 k (two rungs per climb loop), plane 42 cm in front of the capsule
    for sd in (-1, 1): box('%s_Rail%d' % (zn, sd), x + 40, y0 + sd * 28 - 2, Z0, 4, 4, top + 110)
    k = 0
    while 49.0 + 28.6 * k < top - 2:
        box('%s_Rung%02d' % (zn, k), x + 40, y0 - 28, Z0 + 49.0 + 28.6 * k - 3.5, 4, 56, 3.5); k += 1
OUT = {}
zcls = u.load_asset('/Game/Sphirus/Player/Traversal/Zones/BP_Sph_TravZone').generated_class()
for i, (zn, gd) in enumerate(zs['GRID'].items()):
    y0 = (i - 2) * 1500.0; H, boxes = GEO[zn]
    for bn, bx, hw, hz, d in boxes: box('%s_%s' % (zn, bn), X + bx, y0 - hw, Z0, d, 2 * hw, hz)
    if zn == 'Grid_Pole': box('Grid_Pole_Pole', X + 113.5, y0 - 3, Z0, 10, 10, 3 * 124 + 220, CYL)
    if zn == 'Grid_Ladder': ladder(zn, X, y0, 523.0)
    if zn == 'Grid_LedgeHang': box('Grid_LedgeHang_Lip', X + 163, y0 - 310, Z0 + H - 37.5, 9, 620, 6)
    if zn == 'Grid_BracedHang': box('Grid_BracedHang_Lip', X + 38, y0 - 360, Z0 + H - 19, 12, 720, 6)
    z = EAS.spawn_actor_from_class(zcls, u.Vector(X, y0, Z0 + H), u.Rotator(0, 0, 0)); z.set_actor_label('Zone_' + zn); z.set_folder_path(F)
    st = []
    for c, n in gd['steps']: st += [mont(c)] * n
    z.set_editor_property('Steps', st); z.set_editor_property('ZoneName', zn); z.set_editor_property('Radius', 200.0); z.set_editor_property('Mode', 1)
    z.set_editor_property('MIdle', mont(gd['idle']))
    for k, v in (('MUp', 'up'), ('MDown', 'down'), ('MLeft', 'left'), ('MRight', 'right'), ('MTop', 'top'), ('MBottom', 'bottom')):
        z.set_editor_property(k, [mont(c) for c in gd[v]])
    for k in ('XMin', 'XMax', 'YMax'): z.set_editor_property(k, int(gd[k.lower()]))
    if H > 0:                                     # stairs (<= 80 cm risers, step-up traversal) up to raised starts
        n = int(H // 80) + 1
        for k in range(1, n):
            box('%s_Step%d' % (zn, k), X - 250 - 120 * (n - k), y0 - 100, Z0, 120, 200, H * k / n)
    label(zn, X - 300, y0, Z0 + H + 150)
    OUT[zn] = (y0, H, len(st))

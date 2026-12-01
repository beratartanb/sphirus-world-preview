# lab_es.py (in the OPEN lab level): EnviroSense test row (folder TravLab_ES, re-run safe): the pack's own example objects next to the spawn.
# Handrail to walk along, buttons / switches / keypad on a wall panel, a waist-high table edge (sensable box). NOTE Rotator(roll, pitch, yaw).
import unreal as u
EAS = u.get_editor_subsystem(u.EditorActorSubsystem); Z0 = -20000.0; F = 'TravLab_ES'
for a in EAS.get_all_level_actors():
    if str(a.get_folder_path()) == F: EAS.destroy_actor(a)
E = '/Game/DankestThings_EnviroSense/EnviroSense/EnviroSenseExamples/Blueprints/'
CUBE = u.load_asset('/Engine/BasicShapes/Cube'); gray = u.load_asset('/Engine/EngineMaterials/DefaultMaterial'); OUT = {}
def bp(name, x, y, z, yaw=0.0, label=None):
    c = u.load_asset(E + name) or u.load_asset(E.replace('EnviroSenseExamples', 'EnviroSenseCore') + name)
    if not c: OUT[name] = 'MISSING'; return None
    a = EAS.spawn_actor_from_object(c, u.Vector(x, y, Z0 + z), u.Rotator(0, 0, yaw)); a.set_actor_label(label or ('ES_' + name)); a.set_folder_path(F)
    o, e = a.get_actor_bounds(False); OUT[label or name] = (round(o.x), round(o.y), round(o.z - Z0), round(e.x), round(e.y), round(e.z)); return a
def box(name, x, y, z, sx, sy, sz):
    a = EAS.spawn_actor_from_object(CUBE, u.Vector(x + sx / 2.0, y + sy / 2.0, Z0 + z + sz / 2.0), u.Rotator(0, 0, 0)); a.set_actor_scale3d(u.Vector(sx / 100.0, sy / 100.0, sz / 100.0))
    a.set_actor_label(name); a.set_folder_path(F); a.get_editor_property('static_mesh_component').set_material(0, gray); return a
def label(txt, x, y, z):
    t = EAS.spawn_actor_from_class(u.TextRenderActor, u.Vector(x, y, Z0 + z), u.Rotator(0, 0, 180)); r = t.get_editor_property('text_render')
    r.set_editor_property('text', txt); r.set_editor_property('world_size', 36.0); r.set_editor_property('horizontal_alignment', u.HorizTextAligment.EHTA_CENTER); t.set_actor_label('Lbl_ES'); t.set_folder_path(F)
X0, Y0 = -800.0, -900.0     # row to the left of the spawn (-800, 0), walking direction +X
# Handrail: the pack's rail axis is the UP vector of HandRailMesh (class default = a 64 deg stair rail); a level rail needs mesh pitch 90 (demo map does the same per instance).
r = bp('BP_Handrail', X0 - 200.0, Y0 - 60.0, 16.0, 0.0, 'ES_Handrail')   # mesh sits 80 cm above the actor origin -> rail at 96 cm
if r:
    m = [c for c in r.get_components_by_class(u.StaticMeshComponent) if c.get_name() == 'HandRailMesh'][0]
    m.set_relative_rotation(u.Rotator(0, 90, 0), False, False); r.set_editor_property('RailHalfLength', 350.0)
    o, e = r.get_actor_bounds(False); OUT['ES_Handrail'] = (round(o.x), round(o.y), round(o.z - Z0), round(e.x), round(e.y), round(e.z))
# Generic sensable surface (procedural hand trace): the demo's wall block = BP_SensableObjectBase, yaw 90, scale (1, 4, 1)
w = bp('BP_SensableObjectBase', X0 + 330.0, Y0 - 101.0, 110.0, 90.0, 'ES_WallBlock')
if w:
    for c in w.get_components_by_class(u.StaticMeshComponent):
        if c.get_name() == 'StaticMesh': c.set_static_mesh(CUBE)
    w.set_actor_scale3d(u.Vector(1.0, 1.6, 2.2)); o, e = w.get_actor_bounds(False); OUT['ES_WallBlock'] = (round(o.x), round(o.y), round(o.z - Z0), round(e.x), round(e.y), round(e.z))
    OUT['ES_WallBlock_mesh'] = [(c.get_name(), c.get_editor_property('static_mesh').get_name() if c.get_editor_property('static_mesh') else None) for c in w.get_components_by_class(u.StaticMeshComponent)][:4]
bp('BP_Button', X0 + 480.0, Y0 - 70.0, 125.0, -90.0)
label('ENVIROSENSE: walk along the rail, the block and the button (left hand side)', X0, Y0 + 160.0, 240.0)

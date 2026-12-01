# lab_pair.py: paired zones (zone_spec.PAIRED) next to the grid row: player montage chain + a partner SkeletalMeshActor (UEFN mannequin)
# at the same origin, posed on the first frame of its clip until the zone starts. NOTE unreal.Rotator(roll, pitch, yaw). Folder TravLab_Pair.
import unreal as u
P = u.Paths.project_dir() + 'Tools/AssetIntake_20261130/'
zs = {}; exec(compile(open(P + 'zone_spec.py', encoding='utf-8').read(), 'zone_spec', 'exec'), zs)
EAS = u.get_editor_subsystem(u.EditorActorSubsystem); Z0 = -20000.0; F = 'TravLab_Pair'; AT = u.AssetToolsHelpers.get_asset_tools()
for a in EAS.get_all_level_actors():
    if str(a.get_folder_path()) == F: EAS.destroy_actor(a)
CUBE = u.load_asset('/Engine/BasicShapes/Cube'); grid = u.load_asset('/Engine/EngineMaterials/WorldGridMaterial'); gray = u.load_asset('/Engine/EngineMaterials/DefaultMaterial')
MD = zs['ZDIR'] + '/Clips'
def box(name, x, y, z, sx, sy, sz, mat):
    a = EAS.spawn_actor_from_object(CUBE, u.Vector(x + sx / 2.0, y + sy / 2.0, z + sz / 2.0), u.Rotator(0, 0, 0))
    a.set_actor_scale3d(u.Vector(sx / 100.0, sy / 100.0, sz / 100.0)); a.set_actor_label(name); a.set_folder_path(F)
    a.get_editor_property('static_mesh_component').set_material(0, mat); return a
X = 14000.0
box('PairFloor', 13000, 6000, Z0 - 100, 3500, 6000, 100, grid)
l = EAS.spawn_actor_from_class(u.RectLight, u.Vector(X, 8500, Z0 + 1600), u.Rotator(0, -90, 0)); l.set_folder_path(F)
c = l.get_editor_property('rect_light_component'); c.set_editor_property('intensity_units', u.LightUnits.CANDELAS); c.set_editor_property('intensity', 120000.0)
c.set_editor_property('attenuation_radius', 6000.0); c.set_editor_property('source_width', 1200.0); c.set_editor_property('source_height', 1200.0); c.set_editor_property('barn_door_angle', 88.0)
zcls = u.load_asset('/Game/Sphirus/Player/Traversal/Zones/BP_Sph_TravZone').generated_class()
mesh = u.load_asset('/Game/Characters/UEFN_Mannequin/Meshes/SKM_UEFN_Mannequin')
OUT = {}
for i, (zn, pd) in enumerate(zs['PAIRED'].items()):
    y0 = 7000.0 + i * 1500.0
    me = u.load_asset(pd['me']); me.set_editor_property('enable_root_motion', True); me.set_editor_property('force_root_lock', False)
    mn = 'AM_Z_' + pd['me'].split('/')[-1].split('_', 1)[1]
    m = u.load_asset(MD + '/' + mn)
    if m is None:
        f = u.AnimMontageFactory(); f.set_editor_property('source_animation', me); m = AT.create_asset(mn, MD, u.AnimMontage, f)
    lf, ld, lh = pd['ledge']; box(zn + '_Ledge', X + lf, y0 - 250, Z0, ld, 500, lh, gray)
    z = EAS.spawn_actor_from_class(zcls, u.Vector(X, y0, Z0), u.Rotator(0, 0, 0)); z.set_actor_label('Zone_' + zn); z.set_folder_path(F)
    pa = EAS.spawn_actor_from_class(u.SkeletalMeshActor, u.Vector(X + pd['poff'][0], y0, Z0 + pd['poff'][1]), u.Rotator(0, 0, -90)); pa.set_actor_label(zn + '_Partner'); pa.set_folder_path(F)
    sk = pa.get_editor_property('skeletal_mesh_component'); sk.set_skeletal_mesh_asset(mesh) if hasattr(sk, 'set_skeletal_mesh_asset') else sk.set_editor_property('skeletal_mesh_asset', mesh)
    sk.set_editor_property('animation_mode', u.AnimationMode.ANIMATION_SINGLE_NODE)
    pas = u.load_asset(pd['partner']); ad = u.SingleAnimationPlayData(); ad.set_editor_property('anim_to_play', pas); ad.set_editor_property('saved_playing', False); ad.set_editor_property('saved_position', 0.0)
    sk.set_editor_property('animation_data', ad)
    z.set_editor_property('Steps', [m]); z.set_editor_property('ZoneName', zn); z.set_editor_property('Radius', 200.0)
    z.set_editor_property('Partner', pa); z.set_editor_property('PartnerAnim', pas)
    t = EAS.spawn_actor_from_class(u.TextRenderActor, u.Vector(X - 300, y0, Z0 + 200), u.Rotator(0, 0, 180)); r = t.get_editor_property('text_render')
    r.set_editor_property('text', zn); r.set_editor_property('world_size', 40.0); r.set_editor_property('horizontal_alignment', u.HorizTextAligment.EHTA_CENTER); t.set_folder_path(F)
    OUT[zn] = (y0, mn)

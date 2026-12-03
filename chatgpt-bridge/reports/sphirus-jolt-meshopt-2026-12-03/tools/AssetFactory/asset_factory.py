"""asset_factory.py - Sphirus Asset Factory (Blender 5.3 + meshoptimizer 1.3). Run inside Blender:

    blender -b --factory-startup --python asset_factory.py -- --asset rock|window|mask|all --out <dir> [--stage build,validate,optimize,render,export]

Pipeline: reference brief -> Blender modelling (procedural generators below, original work) -> topology / UV -> materials -> geometry validation
-> meshoptimizer (only where it pays: LOD chain for non-Nanite use, cache / fetch order, analysis) -> export (FBX per LOD + glTF without
compression extensions) -> glTF gate (gltf_gate.py) -> Unreal import test (ue_import_test.py, sandbox) -> Nanite / LOD / collision -> visual and performance comparison.

Rules (Sphirus): the source .blend is written once and never modified (optimisation works on copies and is reversible); hero character
assets (face, body, hair, garments) are refused by --asset guard; UV seams, material borders and hard edges are preserved by construction
(split vertices are kept as seams by the simplifier); Nanite meshes get no simplification here (Nanite builds its own clusters).
"""
import bpy, bmesh, math, os, sys, json, time, random
import numpy as np
from mathutils import Vector, Matrix, noise

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import meshopt_bridge as mo

argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
def arg(name, default=None):
    return argv[argv.index(name) + 1] if name in argv else default
OUT = arg('--out', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out'))
ASSETS = arg('--asset', 'all')
STAGES = arg('--stage', 'build,validate,optimize,render,export').split(',')
# external model instead of a generator:  --input <file.blend|.fbx|.glb|.gltf|.obj> --name <AssetName> [--nanite 1] [--role natural|house|organic_story_prop]
INPUT = arg('--input'); IN_NAME = arg('--name'); IN_NANITE = arg('--nanite', '0') == '1'; IN_ROLE = arg('--role', 'prop')
os.makedirs(OUT, exist_ok=True)
HERO_GUARD = ('sph_body', 'sph_face', 'metahuman', 'hair', 'groom', 'garment', 'henley', 'pants', 'mhc_', 'skin', 'face', 'body')

# ------------------------------------------------------------------ helpers
def reset_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.unit_settings.system = 'METRIC'; sc.unit_settings.scale_length = 1.0
    return sc

def material(name, color, rough=0.6, metal=0.0, noise_scale=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    bsdf = m.node_tree.nodes.get('Principled BSDF')
    bsdf.inputs['Base Color'].default_value = (*color, 1.0)
    bsdf.inputs['Roughness'].default_value = rough
    bsdf.inputs['Metallic'].default_value = metal
    if noise_scale > 0:
        nt = m.node_tree
        n = nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = noise_scale; n.inputs['Detail'].default_value = 8.0
        ramp = nt.nodes.new('ShaderNodeValToRGB')
        ramp.color_ramp.elements[0].color = (color[0] * 0.55, color[1] * 0.55, color[2] * 0.55, 1)
        ramp.color_ramp.elements[1].color = (min(1, color[0] * 1.2), min(1, color[1] * 1.2), min(1, color[2] * 1.2), 1)
        nt.links.new(n.outputs['Fac'], ramp.inputs['Fac']); nt.links.new(ramp.outputs['Color'], bsdf.inputs['Base Color'])
    return m

def apply_all(obj):
    bpy.context.view_layer.objects.active = obj
    for m in list(obj.modifiers):
        bpy.ops.object.modifier_apply(modifier=m.name)

def smart_uv(obj, angle=66.0):
    bpy.context.view_layer.objects.active = obj; obj.select_set(True)
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT')
    bpy.ops.uv.smart_project(angle_limit=math.radians(angle), island_margin=0.003)
    bpy.ops.object.mode_set(mode='OBJECT')

def join(objs, name):
    bpy.ops.object.select_all(action='DESELECT')
    for o in objs: o.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]
    bpy.ops.object.join(); objs[0].name = name
    return objs[0]

def tris(obj):
    return sum(len(p.vertices) - 2 for p in obj.data.polygons)

# ------------------------------------------------------------------ generators (original procedural models)
def build_rock():
    """Natural object: mossy boulder with a tree root wrapping over it (forest floor). ~250k triangles source."""
    # Form hierarchy (primary -> tertiary): a weathered granite block = low-frequency mass, a few large planar fracture faces with rounded
    # (weathered) edges, medium lumps, fine grain. Amplitudes are bounded (noise.noise is ~[-1, 1]); fractal() sums were unbounded and
    # produced the earlier crumpled-paper look.
    random.seed(7)
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=7, radius=0.55, location=(0, 0, 0.0))
    rock = bpy.context.active_object; rock.name = 'Rock'
    rock.scale = (1.3, 0.95, 0.68)
    bpy.ops.object.transform_apply(scale=True)
    me = rock.data
    planes = []
    for k in range(7):  # fracture planes: mostly side-facing, one or two on top
        a = random.uniform(0, 2 * math.pi); el = random.uniform(-0.15, 0.75) if k > 1 else random.uniform(0.85, 1.1)
        n = Vector((math.cos(a) * math.cos(el), math.sin(a) * math.cos(el), math.sin(el))).normalized()
        planes.append((n, random.uniform(0.30, 0.42)))
    for v in me.vertices:
        p = v.co.copy()
        q = p + p.normalized() * (0.07 * noise.noise(p * 1.1) + 0.03 * noise.noise(p * 2.7 + Vector((5, 1, 3))))
        for n, o in planes:  # cut toward the plane with a soft knee: flat face, rounded edge
            s = q.dot(n) - o
            if s > -0.04:
                k2 = s + 0.04
                q -= n * (k2 - 0.04 * math.tanh(k2 / 0.04)) * 0.92
        q += q.normalized() * (0.006 * noise.noise(q * 14.0) + 0.0025 * noise.noise(q * 41.0))
        v.co = q
    zmin = min(v.co.z for v in me.vertices)
    for v in me.vertices:  # sit on the ground: lowest 12 % flattened and sunk 4 cm
        v.co.z -= zmin + 0.04
        if v.co.z < 0.0: v.co.z *= 0.2
    rock.data.materials.append(material('M_Rock_Granite', (0.36, 0.35, 0.33), 0.82, 0.0, 6.0))
    # moss mask (vertex colour, R): upward facing, away from the ground - drives the moss layer in Unreal
    me.update(); col = me.color_attributes.new('MossMask', 'BYTE_COLOR', 'POINT')
    for i, v in enumerate(me.vertices):
        m = max(0.0, min(1.0, (v.normal.z - 0.35) * 1.6)) * max(0.0, min(1.0, (v.co.z - 0.06) * 6.0))
        m *= 0.6 + 0.4 * (0.5 + 0.5 * noise.noise(v.co * 6.0))
        col.data[i].color = (m, m, m, 1.0)
    smart_uv(rock, 55)
    # root: draped over the stone - path in plan view, height from a ray cast onto the rock, so it rests ON the surface
    from mathutils.bvhtree import BVHTree
    bvh = BVHTree.FromObject(rock, bpy.context.evaluated_depsgraph_get())
    def drape(xy_pts, r0, r1, name):
        pts = []
        for i, (x, y) in enumerate(xy_pts):
            hit = bvh.ray_cast(Vector((x, y, 3.0)), Vector((0, 0, -1)))
            r = r0 + (r1 - r0) * i / (len(xy_pts) - 1)
            z = (hit[0].z if hit[0] is not None else 0.0) + r * 0.55
            pts.append((x, y, max(z, r * 0.3 - 0.02)))
        cu = bpy.data.curves.new(name, 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = 1.0; cu.bevel_resolution = 5; cu.resolution_u = 6
        sp = cu.splines.new('POLY'); sp.points.add(len(pts) - 1)
        for i, (pt, (x, y, z)) in enumerate(zip(sp.points, pts)):
            pt.co = (x, y, z, 1.0); pt.radius = r0 + (r1 - r0) * i / (len(pts) - 1)
        sp.use_smooth = True
        ob = bpy.data.objects.new(name, cu); bpy.context.collection.objects.link(ob)
        bpy.ops.object.select_all(action='DESELECT'); bpy.context.view_layer.objects.active = ob; ob.select_set(True)
        bpy.ops.object.convert(target='MESH'); ob = bpy.context.active_object
        rm = ob.modifiers.new('Bark', 'DISPLACE'); tex = bpy.data.textures.new(name + 'Tex', 'CLOUDS'); tex.noise_scale = 0.025; rm.texture = tex; rm.strength = 0.006
        apply_all(ob)
        return ob
    n = 40
    main = [(-1.35 + 2.7 * t, -0.42 + 0.55 * t + 0.10 * math.sin(t * 7.0)) for t in (i / (n - 1) for i in range(n))]
    side = [(-0.15 + 0.9 * t, 0.0 - 0.55 * t + 0.05 * math.sin(t * 9.0)) for t in (i / (n // 2 - 1) for i in range(n // 2))]
    roots = [drape(main, 0.055, 0.02, 'RootMain'), drape(side, 0.028, 0.008, 'RootSide')]
    bark = material('M_Root_Bark', (0.18, 0.12, 0.08), 0.9, 0.0, 30.0)
    for r in roots:
        r.data.materials.append(bark); smart_uv(r, 66)
    obj = join([rock] + roots, 'SM_Sph_MossRockRoot')
    for p in obj.data.polygons: p.use_smooth = True
    return obj, {'role': 'natural', 'nanite': True, 'brief': 'forest floor boulder with a tree root wrapped over it'}

def build_window():
    """House object: old wooden casement window with mullions, sill, glass and iron hinges. Hard surface: bevels, sharp + smooth edges."""
    parts = []
    wood = material('M_Wood_OldPine', (0.42, 0.3, 0.19), 0.72, 0.0, 22.0)
    glass = material('M_Glass_Old', (0.6, 0.66, 0.62), 0.08, 0.0)
    iron = material('M_Iron_Rusted', (0.2, 0.13, 0.09), 0.55, 0.85, 40.0)
    def box(name, size, loc, mat, bevel=0.006, segs=3):
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=loc)
        o = bpy.context.active_object; o.name = name; o.scale = size
        bpy.ops.object.transform_apply(scale=True)
        if bevel > 0:
            b = o.modifiers.new('Bevel', 'BEVEL'); b.width = bevel; b.segments = segs; b.limit_method = 'ANGLE'; b.harden_normals = True
        o.data.materials.append(mat)
        parts.append(o); return o
    W, H, D = 1.0, 1.3, 0.09
    box('FrameL', (0.08, D, H), (-W / 2, 0, H / 2), wood); box('FrameR', (0.08, D, H), (W / 2, 0, H / 2), wood)
    box('FrameT', (W + 0.08, D, 0.09), (0, 0, H), wood); box('FrameB', (W + 0.08, D, 0.07), (0, 0, 0.035), wood)
    box('Sill', (W + 0.24, 0.2, 0.05), (0, -0.07, -0.02), wood, 0.012, 4)
    box('MullionV', (0.045, D * 0.7, H - 0.1), (0, 0, H / 2), wood); box('MullionH', (W - 0.04, D * 0.7, 0.045), (0, 0, H * 0.55), wood)
    for i, (x, z) in enumerate([(-0.25, 0.32), (0.25, 0.32), (-0.25, 0.94), (0.25, 0.94)]):
        box('Glass%d' % i, (0.44, 0.006, 0.56), (x, 0.012, z), glass, 0.0)
    for z in (0.18, 1.12):
        box('Hinge%.2f' % z, (0.035, 0.03, 0.12), (-W / 2 - 0.035, -0.03, z), iron, 0.004, 2)
        bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=0.009, depth=0.14, location=(-W / 2 - 0.05, -0.05, z))
        pin = bpy.context.active_object; pin.data.materials.append(iron); parts.append(pin)
    for o in parts: apply_all(o)
    obj = join(parts, 'SM_Sph_OldCasementWindow')
    obj.data.set_sharp_from_angle(angle=math.radians(35))  # hard edges as sharp, curved bevels smooth
    smart_uv(obj, 50)
    return obj, {'role': 'house', 'nanite': False, 'brief': 'old lived-in wooden casement window, iron hinges, rippled old glass'}

def build_mask():
    """Organic complex object: carved wooden ritual mask (story prop). Sculpted features, eye holes, thickness, leather strap."""
    bpy.ops.mesh.primitive_uv_sphere_add(segments=128, ring_count=96, radius=0.12, location=(0, 0, 0))
    m = bpy.context.active_object; m.name = 'MaskShell'
    me = m.data
    bm = bmesh.new(); bm.from_mesh(me)
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.y > 0.015], context='VERTS')  # keep the front half (face looks -Y)
    for v in bm.verts:
        x, y, z = v.co
        v.co.x *= 0.92; v.co.z *= 1.28
        # brow ridge, nose, cheeks, chin, mouth groove (smooth radial bumps on the front surface)
        def bump(cx, cz, r, h):
            d2 = ((v.co.x - cx) ** 2 + (v.co.z - cz) ** 2) / (r * r); return h * math.exp(-d2)
        out = bump(0.0, 0.035, 0.05, 0.010) + bump(0.0, -0.005, 0.018, 0.028) + bump(-0.045, -0.025, 0.03, 0.008) + bump(0.045, -0.025, 0.03, 0.008)
        out += bump(0.0, -0.11, 0.035, 0.008) - bump(0.0, -0.06, 0.012, 0.006) + 0.002 * noise.noise(Vector((x, y, z)) * 120)
        n = v.co.normalized(); v.co += n * out
    bm.to_mesh(me); bm.free()
    # eye holes and mouth slit: boolean with ellipsoids
    cutters = []
    for cx in (-0.042, 0.042):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=24, radius=0.02, location=(cx, -0.12, 0.03))
        c = bpy.context.active_object; c.scale = (1.25, 2.5, 0.65); cutters.append(c)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=24, radius=0.02, location=(0, -0.12, -0.075))
    c = bpy.context.active_object; c.scale = (1.4, 2.5, 0.22); cutters.append(c)
    sol = m.modifiers.new('Thickness', 'SOLIDIFY'); sol.thickness = 0.007; sol.offset = -1
    bpy.context.view_layer.objects.active = m; bpy.ops.object.modifier_apply(modifier='Thickness')
    for c in cutters:
        b = m.modifiers.new('Cut', 'BOOLEAN'); b.object = c; b.operation = 'DIFFERENCE'; b.solver = 'EXACT'
        bpy.ops.object.modifier_apply(modifier='Cut'); bpy.data.objects.remove(c)
    sub = m.modifiers.new('Sub', 'SUBSURF'); sub.levels = 1; bpy.ops.object.modifier_apply(modifier='Sub')
    m.data.materials.append(material('M_Mask_PaintedWood', (0.55, 0.42, 0.3), 0.55, 0.0, 14.0))
    smart_uv(m, 60)
    # leather strap: a thin torus segment behind the mask
    bpy.ops.mesh.primitive_torus_add(major_radius=0.11, minor_radius=0.005, major_segments=96, minor_segments=12, location=(0, 0.035, 0.01), rotation=(0, 0, 0))
    strap = bpy.context.active_object; strap.scale = (1.0, 0.85, 0.25); bpy.ops.object.transform_apply(scale=True)
    bm = bmesh.new(); bm.from_mesh(strap.data); bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.y < 0.0], context='VERTS'); bm.to_mesh(strap.data); bm.free()
    strap.data.materials.append(material('M_Leather_Strap', (0.16, 0.1, 0.07), 0.65, 0.0, 50.0))
    smart_uv(strap, 66)
    obj = join([m, strap], 'SM_Sph_RitualMask')
    for p in obj.data.polygons: p.use_smooth = True
    return obj, {'role': 'organic_story_prop', 'nanite': False, 'brief': 'hand-carved painted wooden ritual mask with leather strap (story object)'}

def build_from_input():
    """External model (read-only: the input file is never written). Imports every mesh, refuses skinned / shape-keyed meshes (hero guard by
    content, not only by name), joins them into one object with applied transforms."""
    ext = os.path.splitext(INPUT)[1].lower()
    if ext == '.blend':
        with bpy.data.libraries.load(INPUT, link=False) as (src, dst):
            dst.objects = list(src.objects)
        for o in dst.objects:
            if o is not None: bpy.context.collection.objects.link(o)
    elif ext == '.fbx': bpy.ops.import_scene.fbx(filepath=INPUT)
    elif ext in ('.glb', '.gltf'): bpy.ops.import_scene.gltf(filepath=INPUT)
    elif ext == '.obj': bpy.ops.wm.obj_import(filepath=INPUT)
    else: raise SystemExit('unsupported input %s' % ext)
    meshes = [o for o in bpy.context.scene.objects if o.type == 'MESH']
    if not meshes: raise SystemExit('no mesh in %s' % INPUT)
    for o in meshes:
        if o.find_armature() or any(m.type == 'ARMATURE' for m in o.modifiers) or (o.data.shape_keys and len(o.data.shape_keys.key_blocks) > 1):
            raise SystemExit('refused: %s is skinned or has shape keys - deforming / morph assets are never auto-simplified' % o.name)
    for o in [o for o in bpy.context.scene.objects if o.type != 'MESH']: bpy.data.objects.remove(o)
    bpy.ops.object.select_all(action='DESELECT')
    for o in meshes: o.select_set(True)
    bpy.context.view_layer.objects.active = meshes[0]
    bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)
    obj = join(meshes, IN_NAME) if len(meshes) > 1 else meshes[0]
    obj.name = IN_NAME
    if not obj.data.uv_layers: smart_uv(obj, 60)
    return obj, {'role': IN_ROLE, 'nanite': IN_NANITE, 'brief': 'external input ' + os.path.basename(INPUT)}

GENERATORS = {'rock': build_rock, 'window': build_window, 'mask': build_mask}
if INPUT:
    if not IN_NAME: raise SystemExit('--input needs --name')
    if any(g in (IN_NAME + os.path.basename(INPUT)).lower() for g in HERO_GUARD):
        raise SystemExit('refused: hero character assets are never auto-simplified (%s)' % INPUT)
    GENERATORS = {IN_NAME: build_from_input}; ASSETS = IN_NAME

# ------------------------------------------------------------------ validation
def validate(obj):
    me = obj.data
    bm = bmesh.new(); bm.from_mesh(me)
    bm.edges.ensure_lookup_table()
    nonmanifold = sum(1 for e in bm.edges if not e.is_manifold and not e.is_boundary)
    boundary = sum(1 for e in bm.edges if e.is_boundary)
    degenerate = sum(1 for f in bm.faces if f.calc_area() < 1e-10)
    loose = sum(1 for v in bm.verts if not v.link_edges)
    ngons = sum(1 for f in bm.faces if len(f.verts) > 4)
    bm.free()
    uv_ok = len(me.uv_layers) > 0
    uv_out = 0
    if uv_ok:
        uv = np.empty(len(me.loops) * 2, dtype=np.float32); me.uv_layers.active.data.foreach_get('uv', uv)
        uv_out = int(np.sum((uv < -0.001) | (uv > 1.001)))
    dims = [round(d, 4) for d in obj.dimensions]
    scale_applied = all(abs(s - 1.0) < 1e-6 for s in obj.scale)
    flipped = 0
    me.calc_loop_triangles()
    res = {
        'triangles': len(me.loop_triangles), 'vertices': len(me.vertices), 'materials': len(me.materials), 'uv_layers': len(me.uv_layers),
        'non_manifold_edges': nonmanifold, 'boundary_edges': boundary, 'degenerate_faces': degenerate, 'loose_vertices': loose, 'ngons': ngons,
        'uv_outside_0_1': uv_out, 'dimensions_m': dims, 'scale_applied': scale_applied,
    }
    res['errors'] = [k for k in ('degenerate_faces', 'loose_vertices') if res[k] > 0] + ([] if uv_ok else ['no_uv']) + ([] if scale_applied else ['scale_not_applied'])
    res['warnings'] = (['non_manifold'] if nonmanifold else []) + (['ngons'] if ngons else []) + (['uv_outside_0_1'] if uv_out else [])
    return res

# ------------------------------------------------------------------ mesh <-> buffers
def mesh_buffers(obj):
    """Triangle corners -> (vertex rows [pos3, normal3, uv2, mat1], indices). Corners that differ in normal / uv / material stay separate."""
    me = obj.data
    me.calc_loop_triangles()
    nt = len(me.loop_triangles)
    loops = np.empty(nt * 3, dtype=np.int64); me.loop_triangles.foreach_get('loops', loops)
    mats = np.empty(nt, dtype=np.int64); me.loop_triangles.foreach_get('material_index', mats)
    lv = np.empty(len(me.loops), dtype=np.int64); me.loops.foreach_get('vertex_index', lv)
    co = np.empty(len(me.vertices) * 3, dtype=np.float32); me.vertices.foreach_get('co', co); co = co.reshape(-1, 3)
    nrm = np.empty(len(me.loops) * 3, dtype=np.float32); me.corner_normals.foreach_get('vector', nrm); nrm = nrm.reshape(-1, 3)
    uv = np.zeros((len(me.loops), 2), dtype=np.float32)
    if me.uv_layers.active:
        u = np.empty(len(me.loops) * 2, dtype=np.float32); me.uv_layers.active.data.foreach_get('uv', u); uv = u.reshape(-1, 2)
    cols = [co[lv[loops]], np.round(nrm[loops], 4), uv[loops], np.repeat(mats, 3)[:, None].astype(np.float32)]
    ca = me.color_attributes.active_color if len(me.color_attributes) else None
    if ca is not None:  # vertex colour masks (moss, wear) survive optimization: columns 9..12, per corner
        c = np.empty(len(ca.data) * 4, dtype=np.float32); ca.data.foreach_get('color', c); c = c.reshape(-1, 4)
        cols.append(np.round(c[lv[loops]] if ca.domain == 'POINT' else c[loops], 3))
    rows = np.concatenate(cols, axis=1)
    return mo.build_indexed(rows)

def buffers_to_mesh(name, verts, idx, materials):
    me = bpy.data.meshes.new(name)
    nv = len(verts); nt = len(idx) // 3
    me.vertices.add(nv); me.vertices.foreach_set('co', verts[:, :3].ravel())
    me.loops.add(nt * 3); me.loops.foreach_set('vertex_index', idx.astype(np.int32))
    me.polygons.add(nt); me.polygons.foreach_set('loop_start', np.arange(0, nt * 3, 3, dtype=np.int32))
    me.polygons.foreach_set('material_index', verts[idx[0::3], 8].astype(np.int32))
    me.polygons.foreach_set('use_smooth', np.ones(nt, dtype=bool))
    uvl = me.uv_layers.new(name='UVMap'); uvl.data.foreach_set('uv', verts[idx][:, 6:8].ravel())
    me.update(calc_edges=True)
    me.normals_split_custom_set(verts[idx][:, 3:6].tolist())
    if verts.shape[1] >= 13:
        ca = me.color_attributes.new('MossMask', 'BYTE_COLOR', 'CORNER'); ca.data.foreach_set('color', verts[idx][:, 9:13].ravel())
    for m in materials: me.materials.append(m)
    o = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(o)
    return o

LOD_PLAN = [(1.0, 0.0), (0.5, 0.004), (0.22, 0.012), (0.08, 0.03)]  # (triangle ratio, max relative error)

def optimize(obj, info):
    """LOD chain with attribute-aware simplification + cache/overdraw/fetch order. Nanite assets: LOD0 reorder only."""
    verts, idx = mesh_buffers(obj)
    pos = verts[:, :3]
    attrs = np.concatenate([verts[:, 3:6], verts[:, 6:8]], axis=1)  # normals and UVs matter
    weights = np.array([0.5, 0.5, 0.5, 1.0, 1.0], dtype=np.float32)
    vsize = 12 + 8 + 8  # the Unreal static mesh vertex: position f32x3, packed tangents 2x4 bytes, UV f16x2 x2
    plan = LOD_PLAN[:1] if info.get('nanite') else LOD_PLAN
    out = []
    for lod, (ratio, err) in enumerate(plan):
        if ratio >= 1.0: new_idx, rel = idx, 0.0
        else: new_idx, rel = mo.simplify(pos, idx, attrs, weights, ratio, err, mo.PERMISSIVE * 0)
        before = mo.analyze(pos, new_idx, vsize)
        v2, i2 = mo.optimize(pos, new_idx, verts)
        after = mo.analyze(v2[:, :3], i2, vsize)
        size_m = float(np.max(np.ptp(pos, axis=0)))
        lo = buffers_to_mesh('%s_LOD%d' % (obj.name, lod), v2, i2, list(obj.data.materials))
        enc_v, enc_i = mo.encoded_size(v2, i2)
        out.append({'lod': lod, 'object': lo.name, 'triangles': len(i2) // 3, 'vertices': len(v2), 'error_relative': round(rel, 5),
                    'error_cm': round(rel * size_m * 100.0, 3), 'gpu_buffer_bytes_est': len(v2) * vsize + len(i2) * 4,
                    'meshopt_encoded_bytes': enc_v + enc_i, 'order_before': before, 'order_after': after, 'meshlets': mo.meshlets(v2[:, :3], i2)})
    return out

# ------------------------------------------------------------------ render comparison (same light, camera, engine)
def setup_render(target_objs, res=640):
    sc = bpy.context.scene
    sc.render.engine = 'BLENDER_EEVEE'
    sc.render.resolution_x = res; sc.render.resolution_y = res
    sc.render.film_transparent = False
    world = bpy.data.worlds.new('W'); sc.world = world; world.use_nodes = True
    world.node_tree.nodes['Background'].inputs['Color'].default_value = (0.18, 0.19, 0.2, 1); world.node_tree.nodes['Background'].inputs['Strength'].default_value = 0.6
    if 'Key' not in bpy.data.objects:
        l = bpy.data.lights.new('Key', 'SUN'); l.energy = 3.2; lo = bpy.data.objects.new('Key', l); lo.rotation_euler = (math.radians(55), 0, math.radians(35)); sc.collection.objects.link(lo)
        c = bpy.data.cameras.new('Cam'); co = bpy.data.objects.new('Cam', c); sc.collection.objects.link(co); sc.camera = co
    return sc

def frame_camera(obj, closeup=False):
    sc = bpy.context.scene; cam = sc.camera
    bb = [obj.matrix_world @ Vector(c) for c in obj.bound_box]
    center = sum(bb, Vector()) / 8; size = max((max(v[i] for v in bb) - min(v[i] for v in bb)) for i in range(3))
    dist = size * (0.9 if closeup else 1.9)
    cam.location = center + Vector((0.55, -1.0, 0.45)).normalized() * dist
    cam.rotation_euler = (center - cam.location).to_track_quat('-Z', 'Y').to_euler()
    cam.data.lens = 85 if closeup else 50

def render(obj, path, closeup=False, wire=False):
    for o in bpy.data.objects:
        if o.type == 'MESH': o.hide_render = (o != obj)
    frame_camera(obj, closeup)
    sc = bpy.context.scene
    sc.render.use_freestyle = False
    if wire:
        mod = obj.modifiers.new('WireView', 'WIREFRAME'); mod.thickness = 0.0015 if obj.dimensions.length < 1 else 0.004; mod.use_replace = False
        mod.use_even_offset = False  # even offset makes long spikes at thin-triangle corners (render artefact, not geometry)
    sc.render.filepath = path
    bpy.ops.render.render(write_still=True)
    if wire: obj.modifiers.remove(obj.modifiers['WireView'])

def image_diff(a, b):
    ia = bpy.data.images.load(a); ib = bpy.data.images.load(b)
    pa = np.array(ia.pixels[:], dtype=np.float32).reshape(-1, 4)[:, :3]; pb = np.array(ib.pixels[:], dtype=np.float32).reshape(-1, 4)[:, :3]
    d = np.abs(pa - pb).max(axis=1)
    bpy.data.images.remove(ia); bpy.data.images.remove(ib)
    return {'rmse': round(float(np.sqrt(np.mean((pa - pb) ** 2))), 5), 'pixels_changed_pct': round(float(np.mean(d > 0.04) * 100), 3)}

# ------------------------------------------------------------------ export
def export_fbx(obj, path):
    bpy.ops.object.select_all(action='DESELECT'); obj.select_set(True); bpy.context.view_layer.objects.active = obj
    bpy.ops.export_scene.fbx(filepath=path, use_selection=True, apply_unit_scale=True, apply_scale_options='FBX_SCALE_UNITS', mesh_smooth_type='OFF',
                             use_tspace=True, add_leaf_bones=False, axis_forward='-Y', axis_up='Z', bake_space_transform=True, use_custom_props=False)
    return os.path.getsize(path)

def export_gltf(obj, path):
    bpy.ops.object.select_all(action='DESELECT'); obj.select_set(True); bpy.context.view_layer.objects.active = obj
    bpy.ops.export_scene.gltf(filepath=path, use_selection=True, export_format='GLB', export_draco_mesh_compression_enable=False, export_apply=True)
    return os.path.getsize(path)

# ------------------------------------------------------------------ main
def run(name):
    if any(g in name.lower() for g in HERO_GUARD):
        raise SystemExit('refused: hero character assets are never auto-simplified (%s)' % name)
    t0 = time.time()
    d = os.path.join(OUT, name); os.makedirs(d, exist_ok=True)
    rep = {'asset': name, 'meshoptimizer': mo.VERSION, 'blender': bpy.app.version_string}
    src_blend = os.path.join(d, name + '_source.blend')
    reset_scene()
    if 'build' in STAGES or not os.path.exists(src_blend):
        obj, info = GENERATORS[name]()
        rep['info'] = info
        bpy.ops.wm.save_as_mainfile(filepath=src_blend, copy=True)   # the source: written once, never modified by later stages
    else:
        bpy.ops.wm.open_mainfile(filepath=src_blend)
    obj = [o for o in bpy.data.objects if o.type == 'MESH'][0]
    info = rep.get('info') or {'nanite': IN_NANITE if INPUT else name == 'rock'}
    rep['source_blend'] = src_blend
    rep['validation'] = validate(obj)
    if rep['validation']['errors']:
        rep['status'] = 'REJECTED by validation'; json.dump(rep, open(os.path.join(d, 'report.json'), 'w'), indent=1); return rep
    lods = optimize(obj, info) if 'optimize' in STAGES else []
    rep['lods'] = lods
    if 'render' in STAGES:
        setup_render([obj])
        render(obj, os.path.join(d, 'r_source.png')); render(obj, os.path.join(d, 'r_source_close.png'), closeup=True)
        render(obj, os.path.join(d, 'w_source.png'), wire=True)
        for L in lods:
            lo = bpy.data.objects[L['object']]
            lo.matrix_world = obj.matrix_world
            p = os.path.join(d, 'r_lod%d.png' % L['lod']); render(lo, p)
            pc = os.path.join(d, 'r_lod%d_close.png' % L['lod']); render(lo, pc, closeup=True)
            render(lo, os.path.join(d, 'w_lod%d.png' % L['lod']), wire=True)
            L['image_diff_vs_source'] = image_diff(os.path.join(d, 'r_source.png'), p)
            L['image_diff_vs_source_closeup'] = image_diff(os.path.join(d, 'r_source_close.png'), pc)
    if 'export' in STAGES:
        rep['exports'] = {}
        rep['exports']['source_fbx_bytes'] = export_fbx(obj, os.path.join(d, name + '_source.fbx'))
        for L in lods:
            lo = bpy.data.objects[L['object']]
            L['fbx_bytes'] = export_fbx(lo, os.path.join(d, '%s_LOD%d.fbx' % (name, L['lod'])))
        rep['exports']['lod0_glb_bytes'] = export_gltf(bpy.data.objects[lods[0]['object']] if lods else obj, os.path.join(d, name + '_LOD0.glb'))
    rep['seconds'] = round(time.time() - t0, 1)
    rep['status'] = 'OK'
    json.dump(rep, open(os.path.join(d, 'report.json'), 'w'), indent=1)
    print('ASSET_FACTORY', name, json.dumps({k: rep[k] for k in ('status', 'seconds')}), [(L['lod'], L['triangles'], L['error_cm']) for L in lods])
    return rep

for n in (GENERATORS if ASSETS == 'all' else ASSETS.split(',')):
    run(n)

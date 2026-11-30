# g_outfit18.py (job: builtins.GO_DRY=True -> analysis only (control); else WRITE through job9 with --new assets): round 18 reference outfits
# (user sheet "SPHIRUS EV / BAHÇE KIYAFETLERİ": 01 evde sabah, 02 veranda, 03 akşam rahatlığı). New garment types are generated from the
# CURRENT body mesh (SKM_Sph_B127_BodyMesh LOD0, same skeleton -> body skin weights, follows every animation as a leader-pose follower):
#   region by skin-weight bone groups + mesh-space cuts (x lateral, y forward, z up), offset along the outward normal by a per-region
#   looseness, Laplacian smoothing of the offset shell (fabric bridges concave anatomy instead of hugging it), then a minimum-offset
#   re-push so nothing sinks into the body. Garments: SHIRT (open-front linen, sleeves rolled to mid forearm, hip-length hem),
#   KNIT (off-shoulder boat neck, long sleeves to the wrist, hip hem), PANTS (loose lounge, waist to ankle), SOCKS, SHOES (slip-on, sole).
import unreal as u, builtins, math, json
DRY = bool(getattr(builtins, 'GO_DRY', True)); ONLY = getattr(builtins, 'GO_ONLY', None)
E = u.EditorAssetLibrary; G = u.GeometryScript_AssetUtils; Q = u.GeometryScript_MeshQueries; BW = u.GeometryScript_BoneWeights; L = u.GeometryScript_List
SRC = '/Game/Sphirus/CharacterLab/B127_20261127/Body/SKM_Sph_B127_BodyMesh'; DIR = '/Game/Sphirus/CharacterLab/B127_20261127/Garments/'
def load_dm():
    dm = u.DynamicMesh(); lod = u.GeometryScriptMeshReadLOD(); lod.lod_type = u.GeometryScriptLODType.SOURCE_MODEL; lod.lod_index = 0
    G.copy_mesh_from_skeletal_mesh(u.load_asset(SRC), dm, u.GeometryScriptCopyMeshFromAssetOptions(), lod); return dm
def positions(dm): return [(v.x, v.y, v.z) for v in L.convert_vector_list_to_array(Q.get_all_vertex_positions(dm, False)[1])]
def triangles(dm):
    r = Q.get_all_triangle_indices(dm, False); TL = [x for x in (r if isinstance(r, tuple) else (r,)) if not isinstance(x, (u.DynamicMesh, bool))][0]
    return [(t.x, t.y, t.z) for t in (L.convert_triangle_list_to_array(TL) if not isinstance(TL, (list, u.Array)) else TL)]
dm0 = load_dm(); P = positions(dm0); T0 = triangles(dm0); NV = len(P)
names = None
r = BW.get_all_bones_info(dm0); r = r if isinstance(r, tuple) else (r,)
for e in r:
    if not isinstance(e, u.DynamicMesh) and hasattr(e, '__len__') and len(e) and hasattr(e[0], 'name'): names = [str(x.name) for x in e]
assert names, 'no bone names'
def grp(pref): return {i for i, n in enumerate(names) if any(n.startswith(p) for p in pref)}
GR = {'neck': grp(('neck', 'head', 'FACIAL')), 'hand': grp(('hand_', 'thumb', 'index', 'middle', 'ring', 'pinky')), 'clav': grp(('clavicle',)),
      'up': grp(('upperarm',)), 'low': grp(('lowerarm_l', 'lowerarm_r')), 'tw2': {i for i, n in enumerate(names) if n.startswith('lowerarm_twist_02') or n.startswith('lowerarm_correctiveRoot')},
      'tw1': {i for i, n in enumerate(names) if n.startswith('lowerarm_twist_01')}, 'thigh': grp(('thigh',)), 'calf': grp(('calf',)), 'foot': grp(('foot', 'ball', 'bigtoe', 'indextoe', 'middletoe', 'ringtoe', 'littletoe')),
      'spine': grp(('spine', 'pelvis'))}
prof = u.GeometryScriptBoneWeightProfile()
def weights(v):
    rr = BW.get_vertex_bone_weights(dm0, v, prof)
    for e in (rr if isinstance(rr, tuple) else (rr,)):
        if isinstance(e, (list, tuple, u.Array)) and (len(e) == 0 or isinstance(e[0], u.GeometryScriptBoneWeight)): return list(e)
    return []
W = []
for v in range(NV):
    w = weights(v); d = {}
    for k, s in GR.items(): d[k] = sum(x.weight for x in w if x.bone_index in s)
    W.append(d)
# vertex normals (area weighted) + outward sign check (torso verts should point away from the body axis)
Nn = [[0.0, 0.0, 0.0] for _ in P]
for a_, b_, c_ in T0:
    A, B, C = P[a_], P[b_], P[c_]; e1 = [B[i] - A[i] for i in range(3)]; e2 = [C[i] - A[i] for i in range(3)]
    n = [e1[1] * e2[2] - e1[2] * e2[1], e1[2] * e2[0] - e1[0] * e2[2], e1[0] * e2[1] - e1[1] * e2[0]]
    for k in (a_, b_, c_):
        for i in range(3): Nn[k][i] += n[i]
for i, n in enumerate(Nn):
    l = math.sqrt(sum(x * x for x in n)) or 1.0; Nn[i] = [x / l for x in n]
tor = [i for i in range(NV) if W[i]['spine'] > 0.7]
cx = sum(P[i][0] for i in tor) / len(tor); cy = sum(P[i][1] for i in tor) / len(tor)
sgn = 1.0 if sum((P[i][0] - cx) * Nn[i][0] + (P[i][1] - cy) * Nn[i][1] for i in tor) > 0 else -1.0
Nn = [[x * sgn for x in n] for n in Nn]
# landmarks (mesh space)
def zq(idx, q):
    z = sorted(P[i][2] for i in idx); return z[min(len(z) - 1, int(q * len(z)))] if z else None
LM = {'height': max(p[2] for p in P), 'clav_z50': zq([i for i in range(NV) if W[i]['clav'] > 0.5], .5), 'clav_z90': zq([i for i in range(NV) if W[i]['clav'] > 0.4], .9),
      'neck_z10': zq([i for i in range(NV) if W[i]['neck'] > 0.5], .1), 'thigh_z90': zq([i for i in range(NV) if W[i]['thigh'] > 0.6], .9), 'thigh_z50': zq([i for i in range(NV) if W[i]['thigh'] > 0.6], .5),
      'calf_z10': zq([i for i in range(NV) if W[i]['calf'] > 0.6], .1), 'calf_z90': zq([i for i in range(NV) if W[i]['calf'] > 0.6], .9), 'foot_z90': zq([i for i in range(NV) if W[i]['foot'] > 0.5], .9),
      'spine_z10': zq(tor, .1), 'spine_z90': zq(tor, .9), 'torso_cy': cy, 'normal_sign': sgn, 'nv': NV, 'tris': len(T0)}
print('GO LM', json.dumps({k: (round(v, 1) if isinstance(v, float) else v) for k, v in LM.items()}))
# ---------------------------------------------------------------------------------------------------------------- garment specs
CZ = LM['clav_z50']; HIPZ = LM['thigh_z90']
def shirt_keep(i):
    x, y, z = P[i]; w = W[i]
    if w['neck'] > 0.3 or w['hand'] > 0.15 or w['tw2'] > 0.35 or z < HIPZ - 14: return False
    if y > cy + 2 and abs(x - cx) < (5.5 + max(0.0, (z - (CZ - 30))) * 0.12) and w['up'] + w['low'] < 0.2: return False      # open front (wider at the collar)
    return True
def shirt_off(i):
    w = W[i]; z = P[i][2]
    if w['up'] + w['low'] + w['tw1'] > 0.5: return 1.5
    return 2.3 + (0.9 if z < HIPZ + 6 else 0.0)
def knit_keep(i):
    x, y, z = P[i]; w = W[i]
    if w['neck'] > 0.2 or w['hand'] > 0.25 or z < HIPZ - 6: return False
    lat = abs(x - cx)
    if z > CZ + 5.0 - min(1.0, max(0.0, (lat - 12.0) / 6.0)) * 7.5 and w['up'] < 0.55: return False   # boat neckline: covers the upper chest centre, drops 7.5 cm over the shoulders (off-shoulder)
    return True
def knit_off(i):
    w = W[i]; return 1.5 if w['up'] + w['low'] + w['tw1'] + w['tw2'] > 0.5 else 2.5
def pants_keep(i):
    x, y, z = P[i]; w = W[i]
    if w['foot'] > 0.45 or z < LM['calf_z10'] - 4 or z > HIPZ + 17 or w['up'] + w['low'] + w['hand'] > 0.05: return False
    return True
def pants_off(i):
    w = W[i]; z = P[i][2]
    return 1.6 if z > HIPZ + 4 else (2.2 if w['thigh'] > 0.5 else 3.0)
def socks_keep(i): return W[i]['foot'] > 0.25 or (W[i]['calf'] > 0.3 and P[i][2] < LM['calf_z10'] + 2)
def socks_off(i): return 0.3
def shoes_keep(i):
    x, y, z = P[i]; return W[i]['foot'] > 0.35 and z < 6.8 + (1.2 if y < cy - 4 else 0.0)
def shoes_off(i): return 0.9 + (0.6 if Nn[i][2] < -0.6 else 0.0)
SPEC = {'Shirt': (shirt_keep, shirt_off, 10, 1.1), 'KnitTop': (knit_keep, knit_off, 18, 1.2), 'LoungePants': (pants_keep, pants_off, 10, 1.2),
        'Socks': (socks_keep, socks_off, 1, 0.25), 'SlipOns': (shoes_keep, shoes_off, 3, 0.8)}
def build(name, keep, off, iters, minoff):
    dm = load_dm(); kv = [keep(i) for i in range(NV)]
    dele = [k for k, t in enumerate(T0) if not (kv[t[0]] and kv[t[1]] and kv[t[2]])]
    used = set()
    for k, t in enumerate(T0):
        if kv[t[0]] and kv[t[1]] and kv[t[2]]: used.update(t)
    info = {'verts': len(used), 'tris': len(T0) - len(dele)}
    if DRY: return info
    # offset + smoothing on the ORIGINAL vertex ids (deleting triangles keeps vertex ids in a DynamicMesh until compacted)
    adj = {i: set() for i in used}
    for t in T0:
        if kv[t[0]] and kv[t[1]] and kv[t[2]]:
            for a_, b_ in ((t[0], t[1]), (t[1], t[2]), (t[2], t[0])): adj[a_].add(b_); adj[b_].add(a_)
    Q2 = {i: [P[i][k] + Nn[i][k] * off(i) for k in range(3)] for i in used}
    for _ in range(iters):
        R2 = {}
        for i in used:
            nb = adj[i]
            if not nb: R2[i] = Q2[i]; continue
            m = [sum(Q2[j][k] for j in nb) / len(nb) for k in range(3)]; R2[i] = [0.5 * Q2[i][k] + 0.5 * m[k] for k in range(3)]
        for i in used:
            dpos = [R2[i][k] - P[i][k] for k in range(3)]; dn = sum(dpos[k] * Nn[i][k] for k in range(3))
            if dn < minoff: R2[i] = [R2[i][k] + Nn[i][k] * (minoff - dn) for k in range(3)]
        Q2 = R2
    allp = [u.Vector(*(Q2[i] if i in used else P[i])) for i in range(NV)]
    u.GeometryScript_MeshEdits.set_all_mesh_vertex_positions(dm, L.convert_array_to_vector_list(allp))
    u.GeometryScript_MeshEdits.delete_triangles_from_mesh(dm, L.convert_array_to_index_list(dele), False)
    u.GeometryScript_Normals.compute_split_normals(dm, u.GeometryScriptSplitNormalsOptions(), u.GeometryScriptCalculateNormalsOptions())
    dst = DIR + 'SKM_Sph_%s_B127' % name
    if not E.does_asset_exist(dst): assert E.duplicate_asset(SRC, dst)
    d = u.load_asset(dst); wo = u.GeometryScriptCopyMeshToAssetOptions(); wl = u.GeometryScriptMeshWriteLOD(); wl.lod_index = 0
    G.copy_mesh_to_skeletal_mesh(dm, d, wo, wl)
    d.set_editor_property('post_process_anim_blueprint', None)
    info['saved'] = E.save_loaded_asset(d, False); info['asset'] = dst; return info
out = {}
for n, (k, o, it, mo) in SPEC.items():
    if ONLY and n not in ONLY: continue
    out[n] = build(n, k, o, it, mo)
print('GO OUT', json.dumps(out))

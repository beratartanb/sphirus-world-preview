"""meshopt_bridge.py - ctypes bridge to meshoptimizer 1.3 (MIT, github.com/zeux/meshoptimizer @ 9e1f07b) for the Sphirus Asset Factory.

Works inside Blender (numpy is bundled) and in any CPython with numpy. The DLL is the pinned build from
C:/Users/berat/SphirusBuild/ThirdParty/build/meshopt/Release/meshoptimizer.dll (rebuild: SphirusBuild/ThirdParty/build_tp.sh),
override with the env var SPH_MESHOPT_DLL.

Data model: an indexed triangle mesh
    positions  float32 (V, 3)   centimetres (Unreal) or metres (Blender) - the simplifier is scale invariant unless ErrorAbsolute
    attributes float32 (V, A)   per-vertex attributes that must survive simplification (normals, UVs, colour), already weighted
    indices    uint32  (T*3,)
Vertices that share a position but differ in an attribute (UV seam, hard edge, material boundary) stay separate vertices; the simplifier
keeps such seams consistent, so UV islands, hard edges and material borders are not broken.
"""
import ctypes, os
import numpy as np

DLL_PATH = os.environ.get('SPH_MESHOPT_DLL', r'C:\Users\berat\SphirusBuild\ThirdParty\build\meshopt\Release\meshoptimizer.dll')
VERSION = '1.3 (9e1f07b159d3cb777f1c67ed31fc11fd117986f4)'

# simplify options (meshoptimizer.h)
LOCK_BORDER = 1 << 0
SPARSE = 1 << 1
ERROR_ABSOLUTE = 1 << 2
PRUNE = 1 << 3
REGULARIZE = 1 << 4
PERMISSIVE = 1 << 5
PRESERVE_FOLDS = 1 << 7


class VertexCacheStats(ctypes.Structure):
    _fields_ = [('vertices_transformed', ctypes.c_uint), ('warps_executed', ctypes.c_uint), ('acmr', ctypes.c_float), ('atvr', ctypes.c_float)]


class VertexFetchStats(ctypes.Structure):
    _fields_ = [('bytes_fetched', ctypes.c_uint), ('overfetch', ctypes.c_float)]


class OverdrawStats(ctypes.Structure):
    _fields_ = [('pixels_covered', ctypes.c_uint), ('pixels_shaded', ctypes.c_uint), ('overdraw', ctypes.c_float)]


class Meshlet(ctypes.Structure):
    _fields_ = [('vertex_offset', ctypes.c_uint), ('triangle_offset', ctypes.c_uint), ('vertex_count', ctypes.c_uint), ('triangle_count', ctypes.c_uint)]


_lib = None


def lib():
    global _lib
    if _lib is None:
        if not os.path.exists(DLL_PATH):
            raise FileNotFoundError('meshoptimizer.dll not found: %s (build it with SphirusBuild/ThirdParty/build_tp.sh)' % DLL_PATH)
        L = ctypes.CDLL(DLL_PATH)
        P, S, F, U = ctypes.c_void_p, ctypes.c_size_t, ctypes.c_float, ctypes.c_uint
        sig = {
            'meshopt_simplifyWithAttributes': (S, [P, P, S, P, S, S, P, S, P, S, P, S, F, U, P]),
            'meshopt_simplify': (S, [P, P, S, P, S, S, S, F, U, P]),
            'meshopt_simplifyScale': (F, [P, S, S]),
            'meshopt_optimizeVertexCache': (None, [P, P, S, S]),
            'meshopt_optimizeOverdraw': (None, [P, P, S, P, S, S, F]),
            'meshopt_optimizeVertexFetch': (S, [P, P, S, P, S, S]),
            'meshopt_generateVertexRemap': (S, [P, P, S, P, S, S]),
            'meshopt_remapVertexBuffer': (None, [P, P, S, S, P]),
            'meshopt_remapIndexBuffer': (None, [P, P, S, P]),
            'meshopt_analyzeVertexCache': (VertexCacheStats, [P, S, S, U, U, U]),
            'meshopt_analyzeVertexFetch': (VertexFetchStats, [P, S, S, S]),
            'meshopt_analyzeOverdraw': (OverdrawStats, [P, S, P, S, S]),
            'meshopt_encodeVertexBuffer': (S, [P, S, P, S, S]),
            'meshopt_encodeVertexBufferBound': (S, [S, S]),
            'meshopt_encodeIndexBuffer': (S, [P, S, P, S]),
            'meshopt_encodeIndexBufferBound': (S, [S, S]),
            'meshopt_buildMeshletsBound': (S, [S, S, S]),
            'meshopt_buildMeshlets': (S, [P, P, P, P, S, P, S, S, S, S, F]),
        }
        for name, (res, args) in sig.items():
            fn = getattr(L, name)
            fn.restype = res
            fn.argtypes = args
        _lib = L
    return _lib


def _p(a):
    return a.ctypes.data_as(ctypes.c_void_p) if a is not None else None


def build_indexed(corner_data):
    """corner_data: float32 (C, K) - one row per triangle corner (position first 3 columns). Returns (unique_rows, indices uint32)."""
    rows = np.ascontiguousarray(corner_data, dtype=np.float32)
    view = rows.view(np.dtype((np.void, rows.dtype.itemsize * rows.shape[1])))
    _, first, inverse = np.unique(view, return_index=True, return_inverse=True)
    return rows[first], inverse.astype(np.uint32).ravel()


def simplify(positions, indices, attributes=None, attribute_weights=None, target_ratio=0.5, target_error=0.01, options=0, vertex_lock=None):
    """Attribute-aware simplification. Returns (new_indices, relative_error). target_error is relative to the mesh extents
    (unless ERROR_ABSOLUTE): 0.01 = 1 % of the bounding size."""
    L = lib()
    pos = np.ascontiguousarray(positions, dtype=np.float32)
    idx = np.ascontiguousarray(indices, dtype=np.uint32)
    out = np.empty_like(idx)
    err = ctypes.c_float(0.0)
    target = max(3, int(len(idx) * target_ratio) // 3 * 3)
    lock = np.ascontiguousarray(vertex_lock, dtype=np.uint8) if vertex_lock is not None else None
    if attributes is not None and attributes.shape[1] > 0:
        att = np.ascontiguousarray(attributes, dtype=np.float32)
        w = np.ascontiguousarray(attribute_weights if attribute_weights is not None else np.ones(att.shape[1]), dtype=np.float32)
        n = L.meshopt_simplifyWithAttributes(_p(out), _p(idx), len(idx), _p(pos), len(pos), 12, _p(att), att.shape[1] * 4, _p(w), att.shape[1], _p(lock), target, float(target_error), int(options), ctypes.byref(err))
    else:
        n = L.meshopt_simplify(_p(out), _p(idx), len(idx), _p(pos), len(pos), 12, target, float(target_error), int(options), ctypes.byref(err))
    return out[:n].copy(), float(err.value)


def scale(positions):
    pos = np.ascontiguousarray(positions, dtype=np.float32)
    return float(lib().meshopt_simplifyScale(_p(pos), len(pos), 12))


def optimize(positions, indices, vertex_data):
    """Vertex cache -> overdraw -> vertex fetch. vertex_data: float32 (V, K) full vertex rows (positions first).
    Returns (vertex_data', indices') with unreferenced vertices dropped."""
    L = lib()
    idx = np.ascontiguousarray(indices, dtype=np.uint32)
    pos = np.ascontiguousarray(positions, dtype=np.float32)
    V = len(pos)
    tmp = np.empty_like(idx)
    L.meshopt_optimizeVertexCache(_p(tmp), _p(idx), len(idx), V)
    tmp2 = np.empty_like(idx)
    L.meshopt_optimizeOverdraw(_p(tmp2), _p(tmp), len(tmp), _p(pos), V, 12, 1.05)
    vd = np.ascontiguousarray(vertex_data, dtype=np.float32)
    outv = np.empty_like(vd)
    n = L.meshopt_optimizeVertexFetch(_p(outv), _p(tmp2), len(tmp2), _p(vd), V, vd.shape[1] * 4)
    return outv[:n].copy(), tmp2


def analyze(positions, indices, vertex_size_bytes):
    """GPU-side efficiency of an index/vertex buffer: post-transform cache, fetch, overdraw (meshoptimizer analyzers)."""
    L = lib()
    pos = np.ascontiguousarray(positions, dtype=np.float32)
    idx = np.ascontiguousarray(indices, dtype=np.uint32)
    vc = L.meshopt_analyzeVertexCache(_p(idx), len(idx), len(pos), 16, 0, 0)
    vf = L.meshopt_analyzeVertexFetch(_p(idx), len(idx), len(pos), int(vertex_size_bytes))
    od = L.meshopt_analyzeOverdraw(_p(idx), len(idx), _p(pos), len(pos), 12)
    return {'acmr': round(vc.acmr, 4), 'atvr': round(vc.atvr, 4), 'overfetch': round(vf.overfetch, 4), 'overdraw': round(od.overdraw, 4)}


def encoded_size(vertex_data, indices):
    """Size of the meshopt-compressed buffers (EXT_meshopt_compression style) - for the glTF / runtime path only."""
    L = lib()
    vd = np.ascontiguousarray(vertex_data, dtype=np.float32)
    idx = np.ascontiguousarray(indices, dtype=np.uint32)
    vb = np.empty(L.meshopt_encodeVertexBufferBound(len(vd), vd.shape[1] * 4), dtype=np.uint8)
    ib = np.empty(L.meshopt_encodeIndexBufferBound(len(idx), len(vd)), dtype=np.uint8)
    nv = L.meshopt_encodeVertexBuffer(_p(vb), len(vb), _p(vd), len(vd), vd.shape[1] * 4)
    ni = L.meshopt_encodeIndexBuffer(_p(ib), len(ib), _p(idx), len(idx))
    return int(nv), int(ni)


def meshlets(positions, indices, max_vertices=64, max_triangles=124, cone_weight=0.25):
    """Meshlet clustering (mesh-shader style); returns the meshlet count and the average fill. Unreal's Nanite builds its own clusters:
    this is for analysis / non-Unreal runtimes only."""
    L = lib()
    pos = np.ascontiguousarray(positions, dtype=np.float32)
    idx = np.ascontiguousarray(indices, dtype=np.uint32)
    bound = L.meshopt_buildMeshletsBound(len(idx), max_vertices, max_triangles)
    ml = (Meshlet * bound)()
    mv = np.empty(bound * max_vertices, dtype=np.uint32)
    mt = np.empty(bound * max_triangles * 3, dtype=np.uint8)
    n = L.meshopt_buildMeshlets(ctypes.cast(ml, ctypes.c_void_p), _p(mv), _p(mt), _p(idx), len(idx), _p(pos), len(pos), 12, max_vertices, max_triangles, cone_weight)
    tri = [ml[i].triangle_count for i in range(n)]
    return {'meshlets': int(n), 'avg_triangles': round(float(np.mean(tri)) if tri else 0.0, 2)}


if __name__ == '__main__':
    # self test: a subdivided grid with a UV seam, simplified to 25 %
    g = 64
    xs, ys = np.meshgrid(np.linspace(0, 1, g), np.linspace(0, 1, g))
    pos = np.stack([xs.ravel(), ys.ravel(), 0.05 * np.sin(xs.ravel() * 9) * np.cos(ys.ravel() * 7)], 1).astype(np.float32)
    quads = np.array([[y * g + x, y * g + x + 1, (y + 1) * g + x, (y + 1) * g + x + 1] for y in range(g - 1) for x in range(g - 1)], dtype=np.uint32)
    idx = np.concatenate([quads[:, [0, 1, 2]], quads[:, [1, 3, 2]]]).ravel().astype(np.uint32)
    new, err = simplify(pos, idx, target_ratio=0.25, target_error=0.02)
    vd, oi = optimize(pos, new, pos)
    print('meshoptimizer', VERSION, 'triangles', len(idx) // 3, '->', len(new) // 3, 'error', round(err, 5), analyze(vd, oi, 12), meshlets(vd, oi))

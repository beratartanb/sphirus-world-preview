"""SPHIRUS glTF import gate: refuse a .glb/.gltf that Unreal 5.9 cannot import faithfully.

Why: UE 5.9 Interchange/GLTFCore knows a fixed extension list (Engine/Plugins/Interchange/Runtime/Source/Parsers/GLTFCore/Private/GLTF/
GLTFAsset.cpp, ToString(EExtension), lines 452-504, read 2026-12-03). Measured 2026-12-03 (sandbox import test): a gltfpack -c / -cc file
(EXT_meshopt_compression) imports NOTHING - Interchange logs a misleading "buffer in BIN chunk is too small" error that does not name the
extension, and an automated AssetImportTask returns 0 objects without raising. KTX2/WebP textures (gltfpack -tc / -tw) are likewise unknown.
This gate turns that into a clear hard stop before the import.

usage:
  python gltf_gate.py <file.glb|file.gltf> [more files]          exit 0 = all PASS, 1 = at least one BLOCK
  python gltf_gate.py --json report.json <files>                 also write a machine report
Standard library only (any Python 3.8+: the UE engine Python, Blender's Python or a system Python)."""
import json, struct, sys, pathlib

# UE 5.9 GLTFCore EExtension list (verified in the installed engine source, see module docstring)
UE59_SUPPORTED = {
    'KHR_materials_pbrSpecularGlossiness', 'KHR_materials_unlit', 'KHR_materials_clearcoat', 'KHR_materials_transmission',
    'KHR_materials_sheen', 'KHR_materials_variants', 'KHR_materials_ior', 'KHR_materials_specular', 'KHR_materials_emissive_strength',
    'KHR_materials_iridescence', 'KHR_materials_anisotropy', 'KHR_materials_volume', 'KHR_texture_transform',
    'KHR_draco_mesh_compression', 'KHR_lights_punctual', 'KHR_lights', 'EXT_lights_ies', 'KHR_blend', 'MSFT_texture_dds',
    'MSFT_packing_normalRoughnessMetallic', 'MSFT_packing_occlusionRoughnessMetallic', 'KHR_mesh_quantization',
}
# known producers of unsupported data, with the fix
HINTS = {
    'EXT_meshopt_compression': 'gltfpack -c/-cc: drop -c/-cc for the Unreal path (keep it for web delivery only)',
    'KHR_meshopt_compression': 'gltfpack -c/-cc (newer spelling): drop it for the Unreal path',
    'KHR_texture_basisu': 'gltfpack -tc (KTX2/Basis): keep PNG/JPEG textures for Unreal; Unreal compresses textures itself',
    'EXT_texture_webp': 'gltfpack -tw (WebP): keep PNG/JPEG for Unreal',
    'EXT_mesh_gpu_instancing': 'gltfpack -mi: Unreal ignores it, instances are lost; export without -mi',
    'KHR_materials_dispersion': 'not in the UE 5.9 list: the parameter is dropped',
}
IMAGE_OK = {'image/png', 'image/jpeg'}


def load(path):
    p = pathlib.Path(path)
    data = p.read_bytes()
    if data[:4] == b'glTF':
        version, length = struct.unpack_from('<II', data, 4)
        off = 12
        while off < length:
            clen, ctype = struct.unpack_from('<II', data, off)
            if ctype == 0x4E4F534A:  # JSON
                return json.loads(data[off + 8: off + 8 + clen].decode('utf-8'))
            off += 8 + clen
        raise ValueError('GLB without a JSON chunk')
    return json.loads(data.decode('utf-8'))


def check(path):
    rep = {'file': str(path), 'verdict': 'PASS', 'blocking': [], 'warnings': []}
    try:
        g = load(path)
    except Exception as e:  # unreadable is a block, never a pass
        rep['verdict'] = 'BLOCK'; rep['blocking'].append('unreadable: %s' % e); return rep
    used = set(g.get('extensionsUsed', [])); required = set(g.get('extensionsRequired', []))
    rep['extensions_used'] = sorted(used); rep['extensions_required'] = sorted(required)
    for ext in sorted(used | required):
        if ext in UE59_SUPPORTED:
            continue
        msg = '%s (%s) not supported by UE 5.9 Interchange' % (ext, 'required' if ext in required else 'used')
        if ext in HINTS: msg += ' - ' + HINTS[ext]
        # data-carrying extensions are always blocking (geometry / textures would be missing); an unknown optional one is a warning
        if ext in required or ext in HINTS:
            rep['blocking'].append(msg)
        else:
            rep['warnings'].append(msg)
    for i, im in enumerate(g.get('images', [])):
        mime = im.get('mimeType') or ('image/png' if str(im.get('uri', '')).lower().endswith('.png') else
                                      'image/jpeg' if str(im.get('uri', '')).lower().endswith(('.jpg', '.jpeg')) else None)
        if mime is not None and mime not in IMAGE_OK:
            rep['blocking'].append('image %d has %s; Unreal imports PNG/JPEG' % (i, mime))
    if 'KHR_mesh_quantization' in used:
        rep['warnings'].append('KHR_mesh_quantization: supported, but positions/UVs are quantized - check the close-up render for UV/position steps')
    meshes = g.get('meshes', [])
    rep['meshes'] = len(meshes)
    rep['primitives'] = sum(len(m.get('primitives', [])) for m in meshes)
    if not meshes:
        rep['blocking'].append('no meshes')
    if rep['blocking']:
        rep['verdict'] = 'BLOCK'
    return rep


def main(argv):
    out = None
    if len(argv) > 1 and argv[0] == '--json':
        out = argv[1]; argv = argv[2:]
    if not argv:
        print(__doc__); return 2
    reps = [check(a) for a in argv]
    for r in reps:
        print('%-5s %s' % (r['verdict'], r['file']))
        for b in r['blocking']: print('      BLOCK:', b)
        for w in r['warnings']: print('      warn :', w)
    if out:
        pathlib.Path(out).write_text(json.dumps(reps, indent=1), encoding='utf-8')
    return 1 if any(r['verdict'] == 'BLOCK' for r in reps) else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))

# Asset factory: measured results, format matrix, traps (2026-12-03)

Evidence, outside the game project:
- factory run `C:/Users/berat/SphirusBuild/AssetFactory/run_20261203b/` (`<asset>/report.json`, renders, FBX / GLB, `gltfpack/gate_report.json`, `ue_import_report.json`);
- in-engine showcase `C:/Users/berat/SphirusBuild/JoltLab/Saved/SphLab/showcase_20261203_181625/` (`summary.json` and `shots/`).

Engines: Blender 4.x (factory, EEVEE), meshoptimizer 1.3, UE 5.9 sandbox `JoltLab` on D3D12. Nothing was imported into `sphirus_UE59`.

The three test assets are procedural originals. They prove the pipeline; they are NOT final art.
- **Mask:** reads as an egg shell, and it renders near-black in Unreal with its imported material.
- **Rock:** the draped root curves show as straight sticks lying on the ground in the in-engine shot. This is a visual FAIL of that detail.

## Numbers

| Asset | Role | LOD triangles | Error (cm) | Close-up pixels changed | ACMR before → after | Overfetch | UE GPU ms, 400 instances |
|---|---|---|---|---|---|---|---|
| rock | natural, Nanite | 83 544 (source; Nanite) | — | — | 1.69 → 1.24 (reorder only) | 2.03 → 1.03 | 2.16 (Nanite) |
| window | house, hard surface | 1876 / 1130 / 874 / 734 | 0 / 0.54 / 1.64 / 4.06 | 0 / 0 / 0.83 / 4.18 % | 1.64 → 1.06 | — | 2.02 / 1.88 / 1.83 / 1.80; auto 1.84 |
| mask | organic / story prop | 126 368 / 63 184 / 27 800 / 10 109 | 0 / 0.01 / 0.027 / 0.1 | 0.015 / 0.226 / 0.866 % | 1.14 → 0.73 | 3.28 → 1.07 | **28.1 / 14.6 / 7.4 / 3.7; auto 8.0** |

Notes on the table:
- The GPU column comes from frame-averaged `RHIGetGPUFrameCycles`: 1280×720, every instance in view, sun + sky light + Lumen defaults, forced LOD per step, 3 s per step.
- The frame maximum (~100–200 ms) in every step is the screenshot frame, not the mesh.

What the numbers say:
- **Mask (dense organic):** the LOD chain is the whole render-cost story. Auto LOD selection is 3.5× cheaper than forced LOD0, with no visible change at mid distance (shots `mask_mid_LOD0..3` look identical).
- **Window (low poly):** LODs buy little (2.02 → 1.80 ms). A small hard-surface prop needs at most 2 LODs; the cache and fetch reorder matters more than the triangle count.
- **Rock:** Nanite with 400 instances costs about the same as the window crowd. Optimizing the Nanite source with meshopt changes nothing in UE; keep the source.

Meshlets and encoding:
- rock: 1856 meshlets (64 / 124); encoded 2.91 MB vs a 4.28 MB GPU-buffer estimate.
- uasset sizes: rock 3.25 MB, window 0.35 MB, mask 9.64 MB (4 LODs at full precision).

gltfpack on `mask_LOD0.glb` (3.78 MB):

| Flags | Size | UE 5.9 import |
|---|---|---|
| `-noq` | 2.28 MB | PASS, 126 368 triangles |
| default (quantized, `KHR_mesh_quantization`) | 1.52 MB | PASS, 126 358 triangles. 10 fewer after import, probably collapsed by quantization (not checked); check UVs on the close-up |
| `-si 0.5` | 0.76 MB | PASS, 63 178 triangles |
| `-c` | 0.54 MB | gate BLOCK; Unreal imports **0 objects** |
| `-cc` | 0.45 MB | gate BLOCK; Unreal imports **0 objects** |

Unreal FBX import (sandbox):
- LOD chains arrive exactly: the window has 4 LODs and 2 box collision primitives; the mask has 4 LODs.
- The rock imported as Nanite with 83 544 source triangles.
- Convex decomposition returned True, but the simple collision count read back as 0. This is NOT verified; check it in the Static Mesh editor before use.

## Format matrix: UE 5.9 Interchange glTF

Source: `GLTFAsset.cpp` lines 452–504, read in the installed engine.

- **Supported:**
  - `KHR_mesh_quantization`, `KHR_draco_mesh_compression`, `KHR_texture_transform`;
  - `KHR_materials_*` (pbrSpecularGlossiness, unlit, clearcoat, transmission, sheen, variants, ior, specular, emissive_strength, iridescence, anisotropy, volume);
  - `KHR_lights_punctual`, `EXT_lights_ies`, `MSFT_texture_dds`, `MSFT_packing_*`.
- **Not supported:** `EXT_meshopt_compression` / `KHR_meshopt_compression` (gltfpack `-c` / `-cc`), `KHR_texture_basisu` (`-tc`), `EXT_texture_webp` (`-tw`), `EXT_mesh_gpu_instancing` (`-mi`).
- **Rule:** FBX per LOD is the primary path into Unreal. glTF only through `gltf_gate.py`. Meshopt-compressed glTF is for web or remote previews only.

## Traps (each seen in this task)

1. **UE 5.9 import enables Nanite by default.** With Nanite on, `get_num_triangles(0)` and the LOD numbers describe the Nanite FALLBACK mesh, not the source. Set `nanite_settings.enabled` explicitly. After turning it off, rebuild the render data (`StaticMeshEditorSubsystem.set_lods` with one 100 % LOD) before reading the numbers.
2. **`-run=pythonscript` has no `StaticMeshEditorSubsystem`** (it returns None). Use a full editor process: `-ExecutePythonScript=` plus a quit-on-done flag.
3. **The meshopt-compressed glTF error is misleading.** Interchange logs "buffer in BIN chunk is too small" (Turkish UI: "BIN öbeğindeki arabellek çok küçük") without naming the extension, and an automated `AssetImportTask` returns empty without raising. The gate exists for this reason.
4. **`set_lod_count` does not exist** in the 5.9 Python API. `set_lods(sm, EditorScriptingMeshReductionOptions)` is the rebuild route.
5. **Unbounded fractal noise sums** (several octaves without normalization) produce a crumpled-paper rock. Use bounded `noise.noise` layers with decreasing amplitude, plus planar fracture cuts for the primary form.
6. **The Blender wireframe modifier with `use_even_offset=True`** spikes at sharp vertices on dense meshes. Set it False for review renders.
7. **The sandbox loads engine-default plugins even when they are disabled in the `.uproject`.** In this run, ModelContextProtocol tried to bind port 8000; it failed harmlessly because the game editor already holds that port. A sandbox must never take the game editor's MCP port; use `-ModelContextProtocolPort=` or disable the plugin in the sandbox config.

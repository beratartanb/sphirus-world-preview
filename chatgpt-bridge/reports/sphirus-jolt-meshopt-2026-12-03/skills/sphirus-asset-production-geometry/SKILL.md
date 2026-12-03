---
name: sphirus-asset-production-geometry
description: "SPHIRUS Asset Production & Geometry Engineering: the reproducible asset factory (Blender build -> validation -> meshoptimizer LODs / vertex-cache / overdraw / fetch order / meshlets / encoded size -> same-light before/after renders -> FBX/GLB export -> glTF import gate -> Unreal import test with Nanite/LOD/collision). Use when producing, optimizing, LOD-ing, compressing or validating environment/prop geometry (trees, roots, rocks, plants, house parts, furniture, masks, story props, equipment) or when a glTF/gltfpack file is headed for Unreal. Not for the hero face/body/hair/garments."
---

# SPHIRUS Asset Production & Geometry Engineering

## Boundaries
- `sphirus-project-assets` decides first whether an OWNED asset already fits. This factory is for what is missing.
- `sphirus-asset-pipeline` owns import mechanics and naming. The `blender-*` skills own modelling, UV, baking and look technique. This skill owns the measured geometry engineering between them and the go/no-go gates.
- **Hero guard.** Never auto-simplify the hero's face, body, hair or garments, or anything skinned with morph targets or cloth topology. `asset_factory.py` refuses names with body/face/hair/garment terms. Those assets go through the character skills by hand.
- **Nanite owns its own LOD.** For Nanite assets, import the SOURCE. A meshopt LOD chain or reorder adds nothing there, because Nanite rebuilds clusters itself. meshopt LODs are for non-Nanite meshes: skinned, translucent / masked foliage cards, small hard-surface props with authored LODs, and web/remote previews.
- **Originals stay.** Each run writes `<asset>_source.blend` and `<asset>_source.fbx` once and never overwrites a vendor or user file. All optimized outputs are new files, so the step is reversible by deleting them.

## Tools (all in `Tools/AssetFactory/`, read their docstrings)

| Tool | What | Run with |
|---|---|---|
| `asset_factory.py` | Builds (procedural original generators or your own object), validates, optimizes, renders same-light comparisons, exports FBX per LOD and GLB, writes `report.json` per asset | `blender -b --factory-startup --python asset_factory.py -- --asset rock\|window\|mask\|all --out <dir>` |
| `meshopt_bridge.py` | ctypes binding to meshoptimizer 1.3. Covers: simplify, simplifyWithAttributes, vertex cache / overdraw / fetch order, remap, analyzers, encoded size, meshlets. DLL path from env `SPH_MESHOPT_DLL` | imported by the factory (Blender Python) |
| `gltf_gate.py` | Hard stop for glTF that UE 5.9 cannot import faithfully. Blocks `EXT_meshopt_compression`, KTX2 / WebP textures, unknown required extensions and non-PNG/JPEG images | `python gltf_gate.py [--json r.json] files...` (exit 1 = BLOCK) |
| `ue_import_test.py` | Inside a SANDBOX editor (full editor process: the `-run=pythonscript` commandlet has no StaticMeshEditorSubsystem): imports the LOD chain, sets Nanite / collision, reads LOD triangles, Nanite flag, collision and bounds back, imports the gltfpack outputs | `set SPH_IMPORT_TEST_QUIT=1` then `UnrealEditor.exe <sandbox.uproject> -ExecutePythonScript="ue_import_test.py <run_dir> <report.json>" -unattended` |
| `SphAssetShowcase` (C++, sandbox plugin `SphirusJolt`) | In-engine same-light shots per forced LOD (close + mid) and a 400-instance render-cost test per LOD + auto, GPU ms from `RHIGetGPUFrameCycles` | `UnrealEditor.exe JoltLab.uproject -game -windowed -ResX=1280 -ResY=720 -SphLabShowcase` → `Saved/SphLab/showcase_<stamp>/` |

Third-party binaries come from `C:/Users/berat/SphirusBuild/ThirdParty/build/meshopt/Release` (`meshoptimizer.dll`, `gltfpack.exe`). Rebuild with `ThirdParty/build_tp.sh`. The pinned versions are in the physics skill's `references/jolt-integration.md` table.

## Pipeline (every asset, in order)
1. **Reference and role.** Natural / house / organic / story; Nanite or not; the closest camera distance.
2. **Model.** Form hierarchy first (primary mass → secondary → tertiary). Bounded noise only (noise.noise ~[-1,1]); unbounded fractal sums give a crumpled-paper look (seen 2026-12-03).
3. **Topology and UV.** Then materials (named slots), then vertex-colour masks where Unreal will blend layers. Example: the rock's `MossMask` survives optimization.
4. **Validate.** The report lists non-manifold edges, degenerate faces, loose verts, ngons, UV outside 0-1, applied scale and dimensions. Errors stop the asset; warnings are listed.
5. **meshoptimizer** (non-Nanite only).
   - LOD plan: (ratio, max relative error) = (1, 0), (0.5, 0.004), (0.22, 0.012), (0.08, 0.03).
   - Use `simplifyWithAttributes` with normals 0.5 and UV 1.0 weights. Vertices are split by normal / UV / material / colour, so seams and hard edges stay.
   - Then vertex cache → overdraw (1.05) → vertex fetch order.
   - Record ACMR / ATVR / overfetch / overdraw before and after, meshlets (64 / 124), and encoded size.
6. **Same-light comparison.** The same EEVEE camera, light and resolution for source and each LOD, wide and close-up, plus a wireframe. Record image RMSE and the % of pixels changed. LOOK at the sheets before any verdict.
7. **Export.** FBX per LOD (`FBX_SCALE_UNITS`, -Y forward, Z up, tangents), plus GLB without Draco.
8. **Gate.** `gltf_gate.py` on any glTF bound for Unreal. gltfpack for Unreal: never `-c` / `-cc` / `-tc` / `-tw` / `-mi`. Quantization (default) is supported; check the close-up for UV steps.
9. **Unreal import** (sandbox first). LOD chain, screen sizes, Nanite flag SET EXPLICITLY (UE 5.9 import turns it on by default), collision (box for hard surface, convex for organic), material slots. Then `SphAssetShowcase`: same-light shots per LOD and the GPU cost per LOD in-engine.
10. **Register.** Add a record in `Docs/AssetRegistry/registry.json`, a line in `CHANGELOG.md`, and the decision.

## Acceptance rules
- Silhouette, close-up detail, UV / material borders, hard / soft edges and normals must hold at the LOD's intended distance.
  - A LOD whose close-up changes more than ~1% of pixels is for distance only. Set its screen size accordingly.
  - Report error in cm, not only relative.
- Technical PASS (numbers), VISUAL (looked at), USER (accepted) stay separate. Procedural factory test assets are pipeline proofs, not final art, until the user accepts them.

Measured results, the format matrix and traps: [references/factory-results-20261203.md](references/factory-results-20261203.md). Shared knowledge protocol: [Docs/AgentKnowledge/README.md](../../../Docs/AgentKnowledge/README.md). Append new lessons to `lessons-inbox.md` in the same task.

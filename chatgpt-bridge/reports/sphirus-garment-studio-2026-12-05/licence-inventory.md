# Garment Studio — licence inventory (verified 2026-12-05)

Rule: nothing non-commercial ships or runs in the production path. "Verified" means the licence text was read in the pinned
clone or the installed package metadata on this machine on the date above, not taken from memory.

## Used in the pipeline

| Component | Version / commit | Licence (verified where) | Use | Commercial use |
|---|---|---|---|---|
| GarmentCode / pygarment | GarmentCode `d449629979028123a5c4dc9e732a2ec19b7fce31`, pygarment 2.0.2 | MIT (`LICENSE` in clone; package metadata) | parametric sewing-pattern programs (`gs_pattern.py`) | yes, keep the MIT notice with any redistributed copy of its code |
| numpy 1.26.4, scipy 1.17.1, matplotlib 3.11.2, contourpy, kiwisolver, cycler | venv | BSD / PSF-style (package metadata) | maths, geodesics, plots | yes |
| PyYAML 6.0.4, svgwrite 1.4.3, svgpathtools 1.8.0, trimesh 5.2.2, pyparsing, fonttools | venv | MIT (package metadata) | design files, pattern curves, mesh utils | yes |
| pillow 13.0.0 | venv | MIT-CMU (HPND) | contact sheets | yes |
| psutil 7.2.2 | venv | BSD-3-Clause | memory guard | yes |
| cairocffi / cssselect2 / tinycss2 / cffi / pycparser | venv (pulled by pygarment extras) | BSD / MIT-0 | not on the active path (PNG export of GarmentCode is stubbed) | yes |
| Blender 5.3 | `C:/Users/berat/Tools/Blender/blender-5.3.0-windows-x64` | GPL-3 program; output files belong to the user (Blender licence FAQ) | sewing / drape / renders | yes (tool use; our scripts that `import bpy` are GPL-compatible if ever distributed) |
| Unreal Engine 5.9, Chaos Cloth, Dataflow, GeometryScript | 5.9.0-60738873 | Epic EULA | runtime cloth, import, QA | yes, under the project's existing Epic EULA |
| SPHIRUS body / face (B127, MHC_Sph8) | project assets | project-owned MetaHuman (MetaHuman licence: Unreal Engine use) | the measured body; garments fit to it | yes, inside Unreal projects |

## Reviewed and NOT used

| Component | Licence | Decision |
|---|---|---|
| GarmentMeasurements `04e9197c37197c5b05c1c86abf5ac503864e0d8f` | GPL-3 (`LICENSE` in clone) | not imported. Measurement definitions re-implemented independently from the anthropometric definitions in `gs_measure.py`; no code copied |
| NvidiaWarp-GarmentCode `63baf6855efdd89b2834b74640f84b3bb0d86b50` | NVIDIA Source Code License for Warp, §3.3: "non-commercially ... for research or evaluation purposes only" | EXCLUDED from production; not installed in the venv. Blender cloth is the drape solver |
| GarmentCode sample bodies (SMPL-derived) | CC BY 4.0 per GarmentCode readme; SMPL itself has its own non-commercial model licence | not used: patterns are driven only by our own body measurements (`body_profile_b127f.json`) |
| cairosvg (native) | LGPL-3 | not used (stub module that skips PNG export) |
| Marvelous Designer | commercial, paid | not required. Optional USD adapter is a documented interface only (`README.md` § Marvelous Designer adapter) |
| TERZI | — | not required by the brief; not used |

## Data and AI

- No generative model is used to create garment geometry. "AI-assisted" design = the agent writes / edits the design YAML
  from a text, measurement or image brief; every inferred detail that a reference cannot prove is written to `unknowns`.
- No NoAI-flagged content is sent to any model. Purchased Fab / Marketplace assets are never published to the public report.
- Fabric parameters are starting values from the UE 5.9 engine source density table, Blender's cloth presets and the studio's
  own calibration (sources listed in `fabrics/fabrics.json`), then calibrated by lab tests.

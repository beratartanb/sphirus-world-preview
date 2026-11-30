# verify_intake.py (2026-11-30): after the file copy, prove the imported folders are complete inside sphirus_UE59.
# For every package under the given roots: registry-visible, and every HARD package dependency (/Game or /Plugin path) resolves to a
# package that exists in this project. Soft references are counted separately (EasyBiomes lost 174 soft refs in a 2026-11-06 migrate).
# Returns a dict; writes the full JSON to Saved/UE59Work/intake/verify_<tag>.json.
import unreal as u, json, os
ROOTS = globals().get('VERIFY_ROOTS') or ['/Game/UltimateTraversals', '/Game/ParkourAnimationSet_Vol2', '/Game/IG_GirlWalks', '/Game/EasyBiomes',
         '/Game/SmartTerrain', '/Game/Asmbly', '/Game/Custom', '/Game/Effects', '/Game/FX', '/Game/Landscape', '/Game/Megascans', '/Game/Meshes',
         '/Game/MSPresets', '/Game/PCG', '/Game/PhysicalMaterials', '/Game/SmartAssets', '/Game/Substrate', '/Game/Textures', '/Game/Levels/PCG',
         '/Game/Audio', '/Game/Input', '/Game/Blueprints']
TAG = globals().get('VERIFY_TAG', 'intake')
ar = u.AssetRegistryHelpers.get_asset_registry()
hard = u.AssetRegistryDependencyOptions(include_soft_package_references=False, include_hard_package_references=True,
                                        include_searchable_names=False, include_soft_management_references=False, include_hard_management_references=False)
soft = u.AssetRegistryDependencyOptions(include_soft_package_references=True, include_hard_package_references=False,
                                        include_searchable_names=False, include_soft_management_references=False, include_hard_management_references=False)
exists_cache = {}
def exists(pkg):
    if pkg not in exists_cache:
        if pkg.startswith('/Script/') or pkg.startswith('/Engine/') : exists_cache[pkg] = True
        else: exists_cache[pkg] = bool(ar.get_assets_by_package_name(pkg)) or u.EditorAssetLibrary.does_directory_exist(pkg) and False
    return exists_cache[pkg]
out = {}
for root in ROOTS:
    pkgs = sorted({str(a.package_name) for a in ar.get_assets_by_path(root, True)})
    miss_h = {}; miss_s = {}
    for p in pkgs:
        for d in (ar.get_dependencies(p, hard) or []):
            d = str(d)
            if d.startswith('/Script/') or d.startswith('/Engine/'): continue
            if not exists(d): miss_h.setdefault(d, []).append(p)
        for d in (ar.get_dependencies(p, soft) or []):
            d = str(d)
            if d.startswith('/Script/') or d.startswith('/Engine/'): continue
            if not exists(d): miss_s.setdefault(d, []).append(p)
    out[root] = {'packages': len(pkgs), 'missing_hard': len(miss_h), 'missing_soft': len(miss_s),
                 'hard_examples': {k: v[:3] for k, v in list(miss_h.items())[:25]}, 'soft_examples': {k: v[:3] for k, v in list(miss_s.items())[:25]}}
d = u.Paths.project_saved_dir() + 'UE59Work/intake/'
open(d + 'verify_%s.json' % TAG, 'w').write(json.dumps(out, indent=1))
{k: (v['packages'], v['missing_hard'], v['missing_soft']) for k, v in out.items()}

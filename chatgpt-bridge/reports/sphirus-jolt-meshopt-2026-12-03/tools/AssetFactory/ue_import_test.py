"""SPHIRUS asset-factory import test, run INSIDE an Unreal editor process (commandlet), never against the game project's live editor.

  set SPH_IMPORT_TEST_QUIT=1
  UnrealEditor.exe <sandbox.uproject> -ExecutePythonScript="ue_import_test.py <factory_run_dir> <report.json>" -unattended -nosplash
  (a full editor process is needed: the -run=pythonscript commandlet has no StaticMeshEditorSubsystem)

What it does, per factory asset (rock / window / mask):
  * imports LOD0 (FBX, Interchange) into /Game/AssetFactory/<asset>/, then LOD1..n into the same static mesh (custom LOD chain),
  * Nanite on for assets the factory marked nanite (rock), off otherwise (hard-surface / small props keep authored LODs),
  * simple collision: box for hard surface, convex decomposition for organic,
  * glTF: imports the gltfpack outputs that the gate PASSED and, as a control, one it BLOCKED (to record what Unreal really does),
  * reads back LOD count, triangles/vertices per LOD, Nanite flag, collision primitive count, material slots, bounds, .uasset size.
Saves only inside the sandbox project (its own Content). The game project is never opened by this script."""
import json, os, sys, glob, traceback
import unreal

ARGS = [a for a in sys.argv[1:] if not a.startswith('-')]
RUN = ARGS[0] if ARGS else ''
OUT = ARGS[1] if len(ARGS) > 1 else os.path.join(RUN, 'ue_import_report.json')
SMS = unreal.get_editor_subsystem(unreal.StaticMeshEditorSubsystem)
if SMS is None:  # -run=pythonscript commandlet: no editor subsystems -> run in a full (sandbox) editor with -ExecutePythonScript instead
    raise SystemExit('StaticMeshEditorSubsystem unavailable (commandlet). Launch: UnrealEditor.exe <sandbox.uproject> '
                     '-ExecutePythonScript="ue_import_test.py <run_dir> <report.json>" -unattended')
EAL = unreal.EditorAssetLibrary
report = {'run': RUN, 'engine': unreal.SystemLibrary.get_engine_version(), 'assets': [], 'gltf': [], 'errors': []}


def import_file(path, dest, name):
    t = unreal.AssetImportTask()
    t.filename = path; t.destination_path = dest; t.destination_name = name
    t.automated = True; t.replace_existing = True; t.save = False
    unreal.AssetToolsHelpers.get_asset_tools().import_asset_tasks([t])
    return [str(p) for p in t.imported_object_paths]


def mesh_stats(sm):
    st = {'lods': SMS.get_lod_count(sm), 'per_lod': []}
    for l in range(st['lods']):
        st['per_lod'].append({'lod': l, 'triangles': sm.get_num_triangles(l), 'vertices': SMS.get_number_verts(sm, l)})
    try:
        st['nanite'] = bool(sm.get_editor_property('nanite_settings').enabled)
    except Exception as e:
        st['nanite'] = 'unknown: %s' % e
    if st.get('nanite') is True:
        st['note'] = 'LOD0 numbers are the Nanite fallback mesh'
        for fn in ('get_num_nanite_triangles', 'get_nanite_triangle_count'):
            if hasattr(sm, fn):
                try: st['nanite_source_triangles'] = getattr(sm, fn)()
                except Exception: pass
    try:
        st['simple_collision_primitives'] = SMS.get_simple_collision_count(sm)
    except Exception as e:
        st['simple_collision_primitives'] = 'unknown: %s' % e
    st['material_slots'] = len(sm.get_editor_property('static_materials'))
    b = sm.get_bounds()
    st['bounds_cm'] = [round(b.box_extent.x * 2, 1), round(b.box_extent.y * 2, 1), round(b.box_extent.z * 2, 1)]
    return st


def first_mesh(paths):
    for p in paths:
        a = unreal.load_asset(p)
        if isinstance(a, unreal.StaticMesh):
            return a
    return None


for asset in ('rock', 'window', 'mask'):
    d = os.path.join(RUN, asset)
    if not os.path.isdir(d):
        continue
    entry = {'asset': asset}
    try:
        rep = json.load(open(os.path.join(d, 'report.json'), encoding='utf-8'))
        nanite = bool(rep['info'].get('nanite'))
        dest = '/Game/AssetFactory/' + asset
        # Nanite asset: import the SOURCE (Nanite builds its own clusters; a meshopt reorder of LOD0 adds nothing there)
        lod0 = os.path.join(d, '%s_source.fbx' % asset) if nanite else os.path.join(d, '%s_LOD0.fbx' % asset)
        paths = import_file(lod0, dest, 'SM_' + asset)
        sm = first_mesh(paths)
        if sm is None:
            raise RuntimeError('no static mesh imported from %s (got %s)' % (lod0, paths))
        entry['imported'] = sm.get_path_name()
        # UE 5.9 import turns Nanite ON by default (seen 2026-12-03): set it explicitly both ways, and read LOD0 numbers only when it is off
        # (with Nanite on, LOD0 render data is the Nanite FALLBACK mesh, not the source).
        ns = sm.get_editor_property('nanite_settings'); ns.enabled = nanite; sm.set_editor_property('nanite_settings', ns)
        if nanite:
            entry['convex_ok'] = SMS.set_convex_decomposition_collisions(sm, 8, 16, 100000)
        else:
            lods = sorted(glob.glob(os.path.join(d, '%s_LOD[1-9].fbx' % asset)))
            entry['lod_import'] = []
            for i, f in enumerate(lods, start=1):
                r = SMS.import_lod(sm, i, f)
                entry['lod_import'].append({'file': os.path.basename(f), 'result': r})
            if rep['info'].get('role') == 'house':
                SMS.add_simple_collisions(sm, unreal.ScriptCollisionShapeType.BOX)
            else:
                entry['convex_ok'] = SMS.set_convex_decomposition_collisions(sm, 4, 16, 100000)
            # authored LOD distances: screen size per LOD (Unreal default auto would override the meshopt chain)
            SMS.set_lod_screen_sizes(sm, [1.0, 0.5, 0.25, 0.1][:SMS.get_lod_count(sm)]) if hasattr(SMS, 'set_lod_screen_sizes') else None
        sm.post_edit_change() if hasattr(sm, 'post_edit_change') else None
        EAL.save_loaded_asset(sm)
        entry['stats'] = mesh_stats(sm)
        f = unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_content_dir()) + 'AssetFactory/%s/SM_%s.uasset' % (asset, asset)
        entry['uasset_bytes'] = os.path.getsize(f) if os.path.exists(f) else None
        entry['factory_lods'] = [{'lod': l['lod'], 'triangles': l['triangles']} for l in rep['lods']]
    except Exception:
        entry['error'] = traceback.format_exc()
    report['assets'].append(entry)

# glTF through Interchange: gate-PASS files and one gate-BLOCK control
gp = os.path.join(RUN, 'gltfpack')
gate = {}
try:
    for r in json.load(open(os.path.join(gp, 'gate_report.json'), encoding='utf-8')):
        gate[os.path.basename(r['file'])] = r['verdict']
except Exception:
    pass
for f in sorted(glob.glob(os.path.join(gp, '*.glb'))):
    name = os.path.splitext(os.path.basename(f))[0]
    e = {'file': os.path.basename(f), 'gate': gate.get(os.path.basename(f), 'n/a')}
    try:
        paths = import_file(f, '/Game/AssetFactory/gltf/' + name, name)
        sm = first_mesh(paths)
        if sm:  # compare like with like: the mask is a non-Nanite asset
            ns = sm.get_editor_property('nanite_settings'); ns.enabled = False; sm.set_editor_property('nanite_settings', ns)
            # force a render-data rebuild (one LOD at 100 %) so LOD0 is the real mesh, not the stale Nanite fallback
            opts = unreal.EditorScriptingMeshReductionOptions()
            opts.set_editor_property('reduction_settings', [unreal.EditorScriptingMeshReductionSettings(1.0, 1.0)])
            e['rebuild_lods'] = SMS.set_lods(sm, opts)
        e['imported_objects'] = len(paths)
        e['stats'] = mesh_stats(sm) if sm else None
        if sm: EAL.save_loaded_asset(sm)
    except Exception:
        e['error'] = traceback.format_exc()
    report['gltf'].append(e)

with open(OUT, 'w', encoding='utf-8') as fh:
    json.dump(report, fh, indent=1, default=str)
unreal.log('UE_IMPORT_TEST wrote ' + OUT)
if '-quit' in ' '.join(sys.argv) or os.environ.get('SPH_IMPORT_TEST_QUIT') == '1':
    unreal.SystemLibrary.quit_editor()

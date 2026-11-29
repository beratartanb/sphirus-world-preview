# gs_probe.py (read-only): GravityScatter API + candidate debris meshes + landmark actors for round 17 P6.
import unreal as u, json, re
out = {}
ss = u.get_editor_subsystem(u.GravityScatterSubsystem) if hasattr(u, 'GravityScatterSubsystem') else None
out['subsys'] = [n for n in dir(u.GravityScatterSubsystem) if not n.startswith('_')] if hasattr(u, 'GravityScatterSubsystem') else 'NONE'
out['settings_cls'] = [n for n in dir(u.GravityScatterSettings) if not n.startswith('_')] if hasattr(u, 'GravityScatterSettings') else 'NONE'
out['gs_classes'] = [n for n in dir(u) if 'Gravity' in n or 'Scatter' in n]
w = u.get_editor_subsystem(u.UnrealEditorSubsystem).get_editor_world()
used = {}; lm = []
for a in u.GameplayStatics.get_all_actors_of_class(w, u.Actor):
    lab = a.get_actor_label(); l = a.get_actor_location()
    if re.search(r'(?i)pond|lake|water|shore|path|step|stair|wood|log|pile|wall|fence|garden|yard|porch|veranda|door|bench|stone', lab):
        lm.append([lab, a.get_class().get_name(), round(l.x), round(l.y), round(l.z)])
    for c in a.get_components_by_class(u.StaticMeshComponent):
        m = c.static_mesh
        if m:
            p = m.get_path_name().split('.')[0]
            if re.search(r'(?i)rock|stone|pebble|twig|branch|stick|leaf|leaves|log|bark|debris|wood|plank|pinecone|cone|root|moss|chip', p):
                used[p] = used.get(p, 0) + (c.get_instance_count() if isinstance(c, u.InstancedStaticMeshComponent) else 1)
out['used_debris'] = sorted(used.items(), key=lambda x: -x[1])[:80]
out['landmarks'] = lm[:200]
ar = u.AssetRegistryHelpers.get_asset_registry(); f = u.ARFilter(class_paths=[u.TopLevelAssetPath('/Script/Engine', 'StaticMesh')], package_paths=['/Game'], recursive_paths=True)
cand = []
for d in ar.get_assets(f):
    p = str(d.package_name)
    if re.search(r'(?i)(pebble|twig|stick|branch_?s|leaf|leaves|debris|pinecone|pine_cone|bark|woodchip|chip|stone_?s|rock_?s|gravel|log_)', p.split('/')[-1]): cand.append(p)
out['cand'] = sorted(cand)[:400]
open(u.Paths.convert_relative_path_to_full(u.Paths.project_saved_dir()) + 'UE59Work/r17/gs_probe.json', 'w', encoding='utf8').write(json.dumps(out, indent=1))
print('GSPROBE', out['subsys'] if isinstance(out['subsys'], str) else len(out['subsys']), len(out['used_debris']), len(lm), len(cand))

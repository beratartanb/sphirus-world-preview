import unreal as u, json
w = u.get_editor_subsystem(u.UnrealEditorSubsystem).get_editor_world(); out = {'map': w.get_path_name(), 'foliage': {}, 'actors': []}
for a in u.GameplayStatics.get_all_actors_of_class(w, u.Actor):
    for c in a.get_components_by_class(u.InstancedStaticMeshComponent):
        m = c.get_editor_property('static_mesh'); key = m.get_name() if m else 'None'
        n = c.get_instance_count(); pts = out['foliage'].setdefault(key, [])
        for i in range(n):
            t = c.get_instance_transform(i, True); l = t.translation
            if -6000 < l.x < 6000 and -4000 < l.y < 11000: pts.append([round(l.x), round(l.y), round(l.z), round(t.scale3d.z, 2)])
    nm = a.get_actor_label()
    if any(k in nm.lower() for k in ('path', 'trail', 'route', 'spline', 'step', 'pond', 'shore', 'boat', 'dock', 'pier', 'door', 'woodpile', 'log', 'stump', 'fence', 'bench', 'mask', 'chop')):
        l = a.get_actor_location(); out['actors'].append([nm, a.get_class().get_name(), round(l.x), round(l.y), round(l.z)])
json.dump(out, open(u.Paths.project_saved_dir() + 'UE59Work/r17/fol_dump.json', 'w'))
print('FOLDUMP', out['map'], {k: len(v) for k, v in out['foliage'].items() if len(v) > 0}, len(out['actors']))

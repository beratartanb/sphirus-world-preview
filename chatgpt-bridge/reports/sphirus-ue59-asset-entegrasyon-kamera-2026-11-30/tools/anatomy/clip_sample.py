# clip_sample.py (exec'd in the editor): CS(path, fps=30) -> dict of component-space bone positions/rotations of an AnimSequence (root motion kept on root).
import unreal as u, json, os
exec(open(r'C:\Users\berat\Documents\Unreal Projects\sphirus_UE59\Tools\Anatomy_20261201\anat_rec.py').read().split('class _AR')[0])
def CS(path, fps=30.0, bones=None):
    a = u.load_asset(path); L = a.get_play_length(); o = u.AnimPoseEvaluationOptions(); o.set_editor_property('extract_root_motion', False)
    bones = bones or BONES; n = int(L * fps) + 1; rows = []
    for i in range(n):
        t = min(L, i / fps); P = u.AnimPoseExtensions.get_anim_pose_at_time(a, t, o); r = {'t': t}
        for b in bones:
            try:
                x = u.AnimPoseExtensions.get_bone_pose(P, b, u.AnimPoseSpaces.WORLD); q = x.rotation
                r[b] = [round(x.translation.x, 2), round(x.translation.y, 2), round(x.translation.z, 2), round(q.x, 4), round(q.y, 4), round(q.z, 4), round(q.w, 4)]
            except Exception: pass
        rows.append(r)
    return {'path': path, 'len': L, 'skel': a.get_skeleton().get_path_name() if hasattr(a, 'get_skeleton') else '', 'rows': rows}
def CSsave(path, tag=None):
    d = u.Paths.project_saved_dir() + 'UE59Work/anat/clip/'; os.makedirs(d, exist_ok=True); r = CS(path)
    json.dump(r, open(d + (tag or path.split('/')[-1]) + '.json', 'w')); return len(r['rows']), r['skel']

# bl_frames25.py (Blender, background): write PNG stills of an mp4 at given frame numbers. Args after --: in.mp4 outdir f1,f2,...
import bpy, sys, os, traceback
a = sys.argv[sys.argv.index('--') + 1:]
try:
    src, od, fr = a[0], a[1], [int(x) for x in a[2].split(',')]; os.makedirs(od, exist_ok=True)
    sc = bpy.context.scene; sc.sequence_editor_create()
    col = sc.sequence_editor.strips if hasattr(sc.sequence_editor, 'strips') else sc.sequence_editor.sequences
    s = col.new_movie('m', src, 1, 1)
    sc.render.resolution_x = s.elements[0].orig_width // 2 * 2 if hasattr(s, 'elements') else 1280; sc.render.resolution_y = s.elements[0].orig_height // 2 * 2 if hasattr(s, 'elements') else 720
    sc.render.resolution_percentage = 50; sc.render.image_settings.file_format = 'PNG'
    for f in fr:
        sc.frame_set(f); sc.render.filepath = os.path.join(od, 'f%04d.png' % f); bpy.ops.render.render(write_still=True)
    open(os.path.join(od, 'done.txt'), 'w').write('ok')
except Exception:
    open(os.path.join(a[1], 'done.txt'), 'w').write(traceback.format_exc())

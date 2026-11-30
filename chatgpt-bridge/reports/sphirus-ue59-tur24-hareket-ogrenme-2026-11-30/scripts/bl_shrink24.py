# bl_shrink24.py (Blender, background): re-encode an mp4 at a smaller size for GitHub (<40 MB). Args after --: in.mp4 out.mp4 scale_percent
import bpy, sys, traceback
a = sys.argv[sys.argv.index('--') + 1:]
try:
    a = sys.argv[sys.argv.index('--') + 1:]; src, dst, pct = a[0], a[1], int(a[2])
    sc = bpy.context.scene; sc.sequence_editor_create()
    s = sc.sequence_editor.strips.new_movie('m', src, 1, 1) if hasattr(sc.sequence_editor, 'strips') else sc.sequence_editor.sequences.new_movie('m', src, 1, 1)
    sc.frame_start = 1; sc.frame_end = s.frame_final_end - 1
    sc.render.resolution_x = s.elements[0].orig_width if hasattr(s, 'elements') else 1920; sc.render.resolution_y = s.elements[0].orig_height if hasattr(s, 'elements') else 1080
    sc.render.resolution_x = int(sc.render.resolution_x * pct / 100) // 2 * 2; sc.render.resolution_y = int(sc.render.resolution_y * pct / 100) // 2 * 2; sc.render.resolution_percentage = 100; sc.render.fps = 30
    (setattr(sc.render.image_settings, 'media_type', 'VIDEO') if hasattr(sc.render.image_settings, 'media_type') else None); sc.render.image_settings.file_format = 'FFMPEG'; sc.render.ffmpeg.format = 'MPEG4'; sc.render.ffmpeg.codec = 'H264'; sc.render.ffmpeg.constant_rate_factor = 'MEDIUM';
    sc.render.filepath = dst; bpy.ops.render.render(animation=True)
except Exception:
    open(a[1] + '.err.txt', 'w').write(traceback.format_exc())

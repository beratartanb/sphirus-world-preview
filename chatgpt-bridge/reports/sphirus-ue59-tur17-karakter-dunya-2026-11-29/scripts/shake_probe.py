import unreal as u
for p in ('/Black_Eye/Content/BP_CameraShake_Handheld_Mild', '/Black_Eye/Content/BP_CameraShake_Handheld'):
    c = u.load_object(None, p + '.' + p.split('/')[-1] + '_C'); d = u.get_default_object(c)
    print('SHAKE', p, c.get_super_class().get_name() if hasattr(c,'get_super_class') else '')
    for n in ('root_shake_pattern', 'single_instance'):
        try:
            v = d.get_editor_property(n); print('  ', n, v)
            if n == 'root_shake_pattern' and v:
                for k in ('location_amplitude_multiplier','location_frequency_multiplier','rotation_amplitude_multiplier','rotation_frequency_multiplier','x','y','z','pitch','yaw','roll','fov','duration','blend_in_time','blend_out_time','location_mode'):
                    try:
                        q = v.get_editor_property(k)
                        if hasattr(q, 'get_editor_property'):
                            q = {kk: q.get_editor_property(kk) for kk in ('amplitude','frequency','initial_offset_type') if True}
                        print('     ', k, q)
                    except Exception as e: pass
        except Exception as e: print('  ', n, 'ERR', e)

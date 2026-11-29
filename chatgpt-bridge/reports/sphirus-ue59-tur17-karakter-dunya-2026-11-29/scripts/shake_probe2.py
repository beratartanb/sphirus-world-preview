import unreal as u
p='/Black_Eye/Content/BP_CameraShake_Handheld_Mild'; c = u.load_object(None, p + '.' + p.split('/')[-1] + '_C'); d = u.get_default_object(c)
v = d.get_editor_property('root_shake_pattern')
for k in ('x','y','z','pitch','yaw','roll','fov'):
    try:
        q = getattr(v, k) if hasattr(v, k) else v.get_editor_property(k)
        print('SHK', k, q.get_editor_property('amplitude'), q.get_editor_property('frequency'))
    except Exception as e: print('SHK', k, 'ERR', str(e)[:120])
print('SHK props', [n for n in dir(v) if not n.startswith('_')][:80])

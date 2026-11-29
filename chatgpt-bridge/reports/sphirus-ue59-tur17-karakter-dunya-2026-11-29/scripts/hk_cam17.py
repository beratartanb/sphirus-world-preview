# hk_cam17.py (prelude, test): round-17 Black Eye camera hooks. Logs the final player camera transform each frame (row.hook.cam) and,
# at builtins.CAM17_T = (t_ctx_begin, t_ctx_end, t_res_pulse), calls AC_Sph_Camera CtxBegin(Kind 20 at the mask bench) / CtxEnd /
# ResPulse(1.0, 2.0) on the pawn's camera component, so the Black Eye shake paths can be measured without the full day flow.
import builtins, unreal as _uk17
_bc17 = builtins.VID_TICKHOOK; _sc17 = {'t0': None, 'done': set()}
def _hkc17(pw, ai, st, w_):
    o = _bc17(pw, ai, st, w_)
    try:
        w = pw.get_world(); t = _uk17.GameplayStatics.get_time_seconds(w)
        if _sc17['t0'] is None: _sc17['t0'] = t
        rt = t - _sc17['t0']; pcm = _uk17.GameplayStatics.get_player_camera_manager(w, 0)
        l = pcm.get_camera_location(); r = pcm.get_camera_rotation()
        pl = pw.get_actor_location(); o['pz'] = [round(pl.x, 1), round(pl.y, 1), round(pl.z, 1)]
        o['cam'] = [round(l.x, 2), round(l.y, 2), round(l.z, 2), round(r.pitch, 3), round(r.yaw, 3), round(r.roll, 3)]
        cc = [c for c in pw.get_components_by_class(_uk17.ActorComponent) if c.get_class().get_name().startswith('AC_Sph_Camera')]
        T = getattr(builtins, 'CAM17_T', None)
        if cc and T:
            c = cc[0]
            if 'set' not in _sc17['done']:
                _sc17['done'].add('set')
                for k, v in (getattr(builtins, 'BE17', None) or {}).items(): c.set_editor_property(k, v, _uk17.PropertyAccessChangeNotifyMode.NEVER)
                o['camset'] = {k: float(c.get_editor_property(k)) for k in (getattr(builtins, 'BE17', None) or {})}
            if rt >= T[0] and 'b' not in _sc17['done']:
                _sc17['done'].add('b'); c.call_method('CtxBegin', (pw, 20, pw.get_actor_location() + _uk17.Vector(80, 0, 0), 0.0))
            if rt >= T[1] and 'e' not in _sc17['done']:
                _sc17['done'].add('e'); c.call_method('CtxEnd', ())
            if rt >= T[2] and 'r' not in _sc17['done']:
                _sc17['done'].add('r'); c.call_method('ResPulse', (1.0, 2.0))
            o['camctx'] = [bool(c.get_editor_property('CtxActive')), round(float(c.get_editor_property('Res')), 3), round(float(c.get_editor_property('SB_Z')), 3), round(float(c.get_editor_property('Open')), 2), round(float(c.get_editor_property('SB_LP')), 2), bool(c.get_editor_property('LookIgn')), bool(c.get_editor_property('ReduceMotion'))]
    except Exception as e: o['camerr'] = repr(e)[:160]
    return o
builtins.VID_TICKHOOK = _hkc17

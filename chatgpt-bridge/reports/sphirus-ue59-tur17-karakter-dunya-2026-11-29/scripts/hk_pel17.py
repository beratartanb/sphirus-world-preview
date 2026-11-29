# hk_pel17.py (prelude, test): logs visible-body (Body) pelvis z in component space and world z minus actor z (row.hook.pel).
import builtins, unreal as _up17
_bp17 = builtins.VID_TICKHOOK
def _hkp17(pw, ai, st, w_):
    o = _bp17(pw, ai, st, w_)
    try:
        cc = [c for c in pw.get_components_by_class(_up17.ActorComponent) if c.get_class().get_name().startswith('AC_Sph_Camera')]
        b = cc[0].get_editor_property('Body'); al = pw.get_actor_location()
        o['pel'] = [b.get_name(), round(b.get_socket_transform('pelvis', _up17.RelativeTransformSpace.RTS_COMPONENT).translation.z, 2), round(b.get_socket_location('pelvis').z - al.z, 2), round(b.get_socket_location('head').z - al.z, 2)]
    except Exception as e: o['pelerr'] = repr(e)[:160]
    return o
builtins.VID_TICKHOOK = _hkp17

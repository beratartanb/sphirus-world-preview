# hk_jq25.py: visible (Manny) world rotations of thigh/calf/upperarm/lowerarm as the three local axis vectors (for signed joint bends).
import builtins, unreal as _uj25
_bj25 = builtins.VID_TICKHOOK
def _hkj25(pw, ai, st, w_):
    o = _bj25(pw, ai, st, w_)
    try:
        vis = [c for c in pw.get_components_by_class(_uj25.SkeletalMeshComponent) if c.get_name() == 'Manny'][0]; q = {}
        for b in ('thigh_l', 'calf_l', 'thigh_r', 'calf_r', 'upperarm_l', 'lowerarm_l', 'upperarm_r', 'lowerarm_r'):
            r = vis.get_socket_rotation(b); f, rt, up = r.get_forward_vector(), r.get_right_vector(), r.get_up_vector()
            q[b] = [round(v, 3) for v in (f.x, f.y, f.z, rt.x, rt.y, rt.z, up.x, up.y, up.z)]
        o['jq'] = q; o['mode'] = str(pw.character_movement.movement_mode).split('.')[-1][:8]
    except Exception as e: o['jqerr'] = repr(e)[:150]
    return o
builtins.VID_TICKHOOK = _hkj25

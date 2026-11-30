# hk_cr24.py: crouch hand IK state per frame - CR_A, body-ABP LedgeAL/AR + LedgeTL/TR, visible hand / thigh / calf sockets, LH/EN weights.
import builtins, unreal as _ur24
_br24 = builtins.VID_TICKHOOK
def _hkr24(pw, ai, st, w_):
    o = _br24(pw, ai, st, w_)
    try:
        vis = [c for c in pw.get_components_by_class(_ur24.SkeletalMeshComponent) if c.get_name() == 'Manny'][0]; bi = vis.get_anim_instance()
        q = lambda v: [round(v.x, 1), round(v.y, 1), round(v.z, 1)]
        o['cr24'] = {'CR_A': round(float(pw.get_editor_property('CR_A')), 2), 'LAL': round(float(bi.get_editor_property('LedgeAL')), 2), 'LAR': round(float(bi.get_editor_property('LedgeAR')), 2),
                     'LTL': q(bi.get_editor_property('LedgeTL')), 'LTR': q(bi.get_editor_property('LedgeTR')), 'ENL': round(float(pw.get_editor_property('EN_AL')), 2), 'LHL': round(float(pw.get_editor_property('LH_AL')), 2),
                     'hl': q(vis.get_socket_location('hand_l')), 'hr': q(vis.get_socket_location('hand_r')), 'tl': q(vis.get_socket_location('thigh_l')), 'cl': q(vis.get_socket_location('calf_l')), 'tr': q(vis.get_socket_location('thigh_r')), 'cr': q(vis.get_socket_location('calf_r'))}
    except Exception as e: o['cr24err'] = repr(e)[:200]
    return o
builtins.VID_TICKHOOK = _hkr24

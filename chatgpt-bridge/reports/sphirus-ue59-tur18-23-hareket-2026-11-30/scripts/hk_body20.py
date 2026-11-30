# hk_body20.py: round 20 body-integrity probe - visible MetaHuman bone positions (world cm) for penetration / broken-limb metrics plus the
# state that explains them (contact, ledge, traversal, touch, montage is in the row already).
import builtins, unreal as _u20
_bb20 = builtins.VID_TICKHOOK
_B20 = ['pelvis', 'spine_03', 'spine_05', 'head'] + [b + s for s in ('_l', '_r') for b in ('clavicle', 'upperarm', 'lowerarm', 'hand', 'middle_01', 'index_01', 'pinky_01', 'thigh', 'calf', 'foot', 'ball')]
_S20 = ('CT_State', 'CT_Kind', 'CT_LastL', 'LG_State', 'TR_Kind', 'MC_St', 'WR_Cnt', 'EN_AL', 'EN_AR', 'CA_L', 'CA_R', 'TA_Assist', 'LG_Dist')
def _hkb20(pw, ai, st, w_):
    o = _bb20(pw, ai, st, w_)
    try:
        vis = [c for c in pw.get_components_by_class(_u20.SkeletalMeshComponent) if c.get_name() == 'Manny'][0]
        o['b20'] = {b: [round(v, 1) for v in (lambda q: (q.x, q.y, q.z))(vis.get_socket_location(b))] for b in _B20}
        o['s20'] = [round(float(pw.get_editor_property(k)), 2) for k in _S20] + [str(pw.character_movement.movement_mode).split('.')[-1][5:9]]
    except Exception as e: o['b20err'] = repr(e)[:160]
    return o
builtins.VID_TICKHOOK = _hkb20

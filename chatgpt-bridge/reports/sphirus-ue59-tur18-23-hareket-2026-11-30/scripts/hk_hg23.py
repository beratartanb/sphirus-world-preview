import builtins, unreal as _uh23
_bh23 = builtins.VID_TICKHOOK
def _hkh23(pw, ai, st, w_):
    o = _bh23(pw, ai, st, w_)
    try:
        vis = [c for c in pw.get_components_by_class(_uh23.SkeletalMeshComponent) if c.get_name() == 'Manny'][0]; bi = vis.get_anim_instance()
        dh = lambda b: [round(v, 1) for v in (lambda q: (q.x, q.y, q.z))(pw.mesh.get_socket_location(b))]
        o['hg'] = [round(float(pw.get_editor_property(k)), 2) for k in ('HG_AL', 'HG_AR', 'CR_A', 'LH_AL', 'EN_AL')] + [round(float(bi.get_editor_property('LedgeAL')), 2), round(float(bi.get_editor_property('LedgeAR')), 2)]
        o['ca'] = [round(float(pw.get_editor_property(k)), 2) for k in ('CA_CL', 'CA_CR', 'CA_L', 'CA_R', 'PS_DAL', 'PS_DAR')]
        o['dh'] = {'hand_l': dh('hand_l'), 'hand_r': dh('hand_r')}
    except Exception as e: o['hgerr'] = repr(e)[:150]
    return o
builtins.VID_TICKHOOK = _hkh23

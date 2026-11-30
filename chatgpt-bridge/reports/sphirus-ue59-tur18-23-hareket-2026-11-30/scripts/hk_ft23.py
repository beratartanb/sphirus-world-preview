import builtins, unreal as _uf23
_bf23 = builtins.VID_TICKHOOK
def _hkf23(pw, ai, st, w_):
    o = _bf23(pw, ai, st, w_)
    try:
        q = lambda v: [round(v.x, 1), round(v.y, 1), round(v.z, 1)]
        o['ft'] = [q(pw.get_editor_property('FT_PR')), round(float(pw.get_editor_property('FT_PDt')), 4), round(float(pw.get_editor_property('FT_VK')), 2), round(float(pw.get_editor_property('GR_PDt')), 4), q(pw.mesh.get_socket_location('foot_r'))]
    except Exception as e: o['fterr'] = repr(e)[:150]
    return o
builtins.VID_TICKHOOK = _hkf23

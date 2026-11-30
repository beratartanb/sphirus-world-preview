# hk_outfit24.py: one-shot GR_SetOutfit(builtins.OUTFIT24, default 6 = reference shirt + trousers) on the first recorder tick, so test
# videos show an opaque normal outfit instead of the pale bodysuit.
import builtins, unreal as _uo24
_bo24 = builtins.VID_TICKHOOK; builtins._OUTF24_DONE = False
def _hko24(pw, ai, st, w_):
    if not builtins._OUTF24_DONE:
        try: pw.call_method('GR_SetOutfit', (int(getattr(builtins, 'OUTFIT24', 6)),)); builtins._OUTF24_DONE = True
        except Exception as e: builtins._OUTF24_DONE = True; print('OUTF24 err', repr(e)[:120])
    o = _bo24(pw, ai, st, w_); o['outfit'] = int(pw.get_editor_property('GR_Outfit')); return o
builtins.VID_TICKHOOK = _hko24

# hk_cmc24.py: CharacterMovement braking / friction / max speed per frame (walk-speed-above-max investigation, round 24).
import builtins, unreal as _uc24
_bc24 = builtins.VID_TICKHOOK
def _hkc24(pw, ai, st, w_):
    o = _bc24(pw, ai, st, w_)
    try:
        c = pw.character_movement; g = lambda k: c.get_editor_property(k)
        o['cmc24'] = [round(c.get_max_speed(), 1), round(g('max_walk_speed'), 1), round(g('max_acceleration')), round(g('braking_deceleration_walking'), 1), round(g('ground_friction'), 2), round(g('braking_friction_factor'), 2), bool(g('use_separate_braking_friction')), round(g('braking_friction'), 2), round(g('min_analog_walk_speed'), 1), round(c.get_analog_input_modifier(), 2), round(c.velocity.length(), 1)]
    except Exception as e: o['cmc24err'] = repr(e)[:200]
    return o
builtins.VID_TICKHOOK = _hkc24

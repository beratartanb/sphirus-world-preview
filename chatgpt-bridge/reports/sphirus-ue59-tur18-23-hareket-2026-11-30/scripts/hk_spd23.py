import builtins, unreal as _us23
_bs23 = builtins.VID_TICKHOOK
def _hks23(pw, ai, st, w_):
    o = _bs23(pw, ai, st, w_)
    try:
        c = pw.character_movement; m = pw.get_component_by_class(_us23.ActorComponent) if False else None
        mo = [x for x in pw.get_components_by_class(_us23.ActorComponent) if x.get_name() == 'SphMotion'][0]
        o['spd'] = [round(c.get_max_speed()), round(c.max_walk_speed), str(ai.get_editor_property('root_motion_mode')).split('.')[-1], bool(pw.is_playing_root_motion()), str(pw.get_editor_property('Gait')).split('.')[-1][-12:], round(mo.get_editor_property('DmCap')), round(mo.get_editor_property('GaitV')), round(mo.get_editor_property('TurnCap')), round(mo.get_editor_property('SpeedScale'), 2), round(float(pw.get_editor_property('SphContextSpeedScale')), 2), str(pw.get_editor_property('WalkSpeeds'))[-40:]]
    except Exception as e: o['spderr'] = repr(e)[:200]
    return o
builtins.VID_TICKHOOK = _hks23

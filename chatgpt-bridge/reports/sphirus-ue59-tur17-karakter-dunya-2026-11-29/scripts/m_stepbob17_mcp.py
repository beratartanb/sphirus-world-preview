# m_stepbob17_mcp.py (MCP, in-memory): round 17 Black Eye camera, part 2, in AC_Sph_Camera (single camera owner).
# 1) Selective step bob: camera height follows a fraction of the visible body's real pelvis bob (pelvis z minus its 1.5 Hz low-pass), so
#    the bob is in phase with the actual foot contacts. Only on the ground, at walk/jog speeds (fades in 80..180 cm/s, x SB_Spr at sprint),
#    scaled by enclosure (interior SB_In .. garden/forest SB_Out via the existing Open probe), off during station contexts, ignored look
#    input (cinematic/stations) and ReduceMotion. Clamped +-2.5 cm.
# 2) Resonance pulse uses the 1 s BP_CameraShake_Handheld burst (the Mild pattern lasts 35 s and kept shaking after the pulse).
import json, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'ClaudeUnreal_20261105')); import umcp; umcp.init()
umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
NL = chr(10); BQ = chr(96); PA = '/Game/Sphirus/Player/Camera/AC_Sph_Camera'; BP = PA + '.AC_Sph_Camera'
have = json.dumps(T('BlueprintToolsets.BlueprintToolset.ListVariables', {'blueprint': {'refPath': BP}}))
for n, ed in (('SB_LP', 0), ('SB_Z', 0), ('SB_K', 1), ('SB_In', 1), ('SB_Out', 1), ('SB_Spr', 1)):
    if '"%s"' % n not in have:
        T('BlueprintToolsets.BlueprintToolset.AddVariable', {'blueprint': {'refPath': BP}, 'name': n, 'typeName': 'float'})
        if ed: T('BlueprintToolsets.BlueprintToolset.SetVariableInstanceEditable', {'blueprint': {'refPath': BP}, 'variableName': n, 'bInstanceEditable': True})
T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False})
def K(f): return BQ + 'KismetMathLibrary.' + f + BQ
def S(v): return '(' + BQ + 'self.' + v + BQ + ')'
def SET(v, e): return '(set ' + BQ + 'self.' + v + BQ + ' ' + e + ')'
def read(): return T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': ''})['content']['returnValue']
def edit(old, new, tag):
    rv = read(); c = rv['dsl'].count(old)
    if c != 1: print('SKIP', tag, c); return False
    r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rv['revision'], 'scope': '', 'edits': [{'oldString': old, 'newString': new}]})
    ok = not (isinstance(r2, dict) and r2.get('isError')); print('EDIT', tag, 'ok' if ok else str(r2)[:1500]); return ok
rv = read()
if 'self.SB_Z' + BQ not in rv['dsl']:
    old = '    (set %sSpringArmComponent.SocketOffset%s (%s 0.0 %s %s) %s)' % (BQ, BQ, K('MakeVector'), S('Y'), S('Z'), S('Arm'))
    DT = '(%s DeltaSeconds 0.004 0.05)' % K('FClamp')
    PZ = '(.z (.location (%sSceneComponent.GetSocketTransform%s %s "pelvis" "RTS_Component")))' % (BQ, BQ, S('Body'))
    GND = '(%sNavMovementComponent.IsMovingOnGround%s (%sPawn.GetMovementComponent%s _ascharacter))' % (BQ, BQ, BQ, BQ)
    OK = '(and (and %s (not %s)) (and (not %s) (not %s)))' % (GND, S('CtxActive'), S('LookIgn'), S('ReduceMotion'))
    G = '(* (* (%s _returnvalue_6 80.0 180.0 0.0 1.0) (%s _returnvalue_6 420.0 600.0 1.0 %s)) (%s %s %s %s))' % (
        K('MapRangeClamped'), K('MapRangeClamped'), S('SB_Spr'), K('Lerp'), S('SB_In'), S('SB_Out'), S('Open'))
    blk = ['    ' + SET('SB_LP', '(%s %s %s %s 1.5)' % (K('FInterpTo'), S('SB_LP'), PZ, DT)),
           '    ' + SET('SB_Z', '(%s %s (%s (%s (* (* (- %s %s) %s) %s) 0.0 %s) -2.5 2.5) %s 14.0)' % (
               K('FInterpTo'), S('SB_Z'), K('FClamp'), K('SelectFloat'), PZ, S('SB_LP'), S('SB_K'), G, OK, DT)),
           '    (set %sSpringArmComponent.SocketOffset%s (%s 0.0 %s (+ %s %s)) %s)' % (BQ, BQ, K('MakeVector'), S('Y'), S('Z'), S('SB_Z'), S('Arm'))]
    edit(old, NL.join(blk), 'stepbob')
else: print('STEPBOB already')
rv = read(); M = 'BP_CameraShake_Handheld_Mild.BP_CameraShake_Handheld_Mild_C'; H = 'BP_CameraShake_Handheld.BP_CameraShake_Handheld_C'
for fn, nxt in (('(fn ' + BQ + 'ResPulse' + BQ, '(fn ' + BQ + 'ResStop' + BQ), ('(fn ' + BQ + 'ResStop' + BQ, None)):
    rv = read(); d = rv['dsl']; a = d.index(fn); b = d.index(nxt) if nxt else len(d); seg = d[a:b]
    if M in seg: edit(seg, seg.replace(M, H), 'res-class ' + fn[5:-1])
print('STEPBOB17', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:300])
d = read()['dsl']; print('VERIFY sb', d.count('self.SB_Z' + BQ), 'mild', d.count(M), 'handheld', d.count(H))

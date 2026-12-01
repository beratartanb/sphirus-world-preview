# m_cam27_mcp.py (2026-12-01): AC_Sph_Camera director v2 - the profile is DATA on the single owner, more states.
#   Traversal profile arrays indexed by TravKind 0..6 (none, ladder/pole, wall, hang, vault, acrobatics, paired): CP_L (distance), CP_Z (height),
#     CP_Y (side-offset reduction 0..1). Replaces the literals of m_cam26.
#   State profile arrays indexed 0 crouch, 1 air, 2 stealth, 3 fear, 4 sharp turn: CS_L, CS_Z, CS_Fov.
#   New weights: DS_St / DS_Fe from Mood (1 stealth, 2 fear; written by gameplay, 0 today), DS_Turn from the turn rate of the travel direction.
#   FOV term DS_FovAdd (filtered) added at SetFieldOfView. Everything stays inside the DS_On master and the Reduce Motion scale.
# --vars, then run (single-line edits), then --defaults.
import sys
sys.path.insert(0, r'C:\Users\berat\Documents\Unreal Projects\sphirus_UE59\Tools\ClaudeUnreal_20261105'); import umcp; umcp.init(); umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
PA = '/Game/Sphirus/Player/Camera/AC_Sph_Camera'; BP = PA + '.AC_Sph_Camera'; BQ = chr(96)
def q(s): return s.replace("'", BQ)
def P(*a): print(*a, flush=True)
CPL = [0.0, 10.0, 10.0, 5.0, -35.0, -10.0, 20.0]; CPZ = [0.0, -38.0, -20.0, -50.0, -40.0, -40.0, -20.0]; CPY = [0.0, 0.5, 0.4, 0.5, 0.0, 0.0, 0.3]
CSL = [-22.0, 16.0, -30.0, -18.0, 14.0]; CSZ = [0.0, 0.0, -8.0, 0.0, 0.0]; CSF = [0.0, 0.0, -2.0, 3.0, 0.0]
if '--vars' in sys.argv:
    for n in ('CP_L', 'CP_Z', 'CP_Y', 'CS_L', 'CS_Z', 'CS_Fov'):
        P(n, str(T('BlueprintToolsets.BlueprintToolset.AddVariable', {'blueprint': {'refPath': BP}, 'name': n, 'typeName': 'float', 'options': {'containerType': 'Array', 'category': 'Director'}}))[:70])
    for n in ('DS_St', 'DS_Fe', 'DS_Turn', 'DS_PHd', 'DS_FovAdd'): P(n, str(T('BlueprintToolsets.BlueprintToolset.AddVariable', {'blueprint': {'refPath': BP}, 'name': n, 'typeName': 'float'}))[:70])
    P('Mood', str(T('BlueprintToolsets.BlueprintToolset.AddVariable', {'blueprint': {'refPath': BP}, 'name': 'Mood', 'typeName': 'int', 'options': {'category': 'Director'}}))[:70])
    P('COMPILE', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:200]); sys.exit(0)
if '--defaults' in sys.argv:
    code = '\n'.join(['import unreal as u', 'a = u.load_asset(%r); c = u.get_default_object(a.generated_class())' % PA,
                      'for k, v in %r.items(): c.set_editor_property(k, v)' % {'CP_L': CPL, 'CP_Z': CPZ, 'CP_Y': CPY, 'CS_L': CSL, 'CS_Z': CSZ, 'CS_Fov': CSF},
                      'a.modify()', "str((list(c.get_editor_property('CP_Z')), list(c.get_editor_property('CS_L')), c.get_editor_property('DS_On')))"])
    r = umcp.tool('call_tool', {'toolset_name': 'editor_toolset.toolsets.python_scripting.PythonScriptingTools', 'tool_name': 'execute_python', 'arguments': {'script': {'language': 'Python', 'content': code}}})
    P('DEFAULTS', str(r)[:300]); sys.exit(0)
M = "'KismetMathLibrary."
OWN = "('Actor.Instigator' ('self.GetOwner' self))"; VEL = "('Actor.GetVelocity' %s)" % OWN
DT = "(%sFClamp' DeltaSeconds 0.004 0.05)" % M
RMH = "(%sSelectFloat' 0.5 1.0 ('self.ReduceMotion'))" % M; RMS = "(%sSelectFloat' 0.35 1.0 ('self.ReduceMotion'))" % M
def fi(var, target, rate): return "(set 'self.%s' (%sFInterpTo' ('self.%s') %s %s %s))" % (var, M, var, target, DT, rate)
def item(arr, idx): return "('|GetArrayItem' ('self.%s') %s)" % (arr, idx)
KI = "(%sClamp' ('self.TravKind') 0 6)" % M
W = ["('self.DS_Cr')", "('self.DS_Air')", "('self.DS_St')", "('self.DS_Fe')", "('self.DS_Turn')"]
def wsum(arr):
    e = "(* %s %s)" % (W[0], item(arr, 0))
    for i in range(1, 5): e = "(+ %s (* %s %s))" % (e, W[i], item(arr, i))
    return e
SPD = "(%sVSizeXY' %s)" % (M, VEL)
HD = "(%sDegAtan2' (.y %s) (.x %s))" % (M, VEL, VEL)
TURN = "(%sSelectFloat' (%sMapRangeClamped' (/ (%sAbs' (%sNormalizeAxis' (- %s ('self.DS_PHd')))) %s) 60.0 240.0 0.0 1.0) 0.0 (> %s 80.0))" % (M, M, M, M, HD, DT, SPD)
NEW_BEFORE_DTL = [
    fi('DS_St', "(%sSelectFloat' 1.0 0.0 (== ('self.Mood') 1))" % M, '1.5'),
    fi('DS_Fe', "(%sSelectFloat' 1.0 0.0 (== ('self.Mood') 2))" % M, '1.5'),
    fi('DS_Turn', TURN, '4.0'),
    "(set 'self.DS_PHd' (%sSelectFloat' %s ('self.DS_PHd') (> %s 80.0)))" % (M, HD, SPD),
    fi('DS_FovAdd', "(* (* %s %s) ('self.DS_On'))" % (wsum('CS_Fov'), RMH), '2.0'),
]
def edit(find, fn, mark, scope='EventGraph/self.ReceiveTick'):
    r = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': scope})
    if isinstance(r.get('content'), str): P('READ FAIL', str(r)[:400]); sys.exit(1)
    rv = r['content']['returnValue']; d = rv['dsl']
    lines = [l for l in d.split('\n') if find in l]; assert len(lines) == 1, (find, len(lines)); old = lines[0]
    if mark in old or (mark == 'BLOCK' and 'self.DS_FovAdd' + BQ + ' (' in d): P('CAM27', find[-26:], 'already'); return
    new = fn(old); ind = old[:len(old) - len(old.lstrip())]
    if isinstance(new, list): new = '\n'.join(ind + q(x) for x in new)
    r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rv['revision'], 'scope': scope, 'edits': [{'oldString': old, 'newString': new}]})
    P('CAM27', find[-26:], 'ok' if not (isinstance(r2, dict) and r2.get('isError')) else str(r2)[:1500])
edit(q("(set 'self.DT_L' "), lambda o: NEW_BEFORE_DTL + [fi('DT_L', item('CP_L', KI), "('self.CL_K')")], 'CP_L')
edit(q("(set 'self.DT_Z' "), lambda o: [fi('DT_Z', item('CP_Z', KI), "('self.CL_K')")], 'CP_Z')
edit(q("(set 'self.DT_Y' "), lambda o: [fi('DT_Y', item('CP_Y', KI), "('self.CL_K')")], 'CP_Y')
edit(q("(set 'self.L' (+ ('self.L') (* (* (+ "), lambda o: ["(set 'self.L' (+ ('self.L') (* (* (+ %s ('self.DT_L')) %s) ('self.DS_On'))))" % (wsum('CS_L'), RMH)], 'CS_L')
edit(q("(set 'self.Z' (+ ('self.Z') (* (+ (* "), lambda o: ["(set 'self.Z' (+ ('self.Z') (* (+ (* (+ ('self.DT_Z') %s) %s) (* ('self.DS_LandZ') %s)) ('self.DS_On'))))" % (wsum('CS_Z'), RMH, RMS)], 'CS_Z')
edit(q("('CameraComponent.SetFieldOfView' ('self.Cine') "), lambda o: ["('CameraComponent.SetFieldOfView' ('self.Cine') (+ ('self.Fov') ('self.DS_FovAdd')))"], 'DS_FovAdd')
P('CAM27 COMPILE', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:300])

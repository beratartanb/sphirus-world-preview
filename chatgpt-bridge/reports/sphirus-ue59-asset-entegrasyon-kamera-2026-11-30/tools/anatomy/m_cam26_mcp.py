# m_cam26_mcp.py (2026-12-01): AC_Sph_Camera - Organic Camera Director v1 inside the single camera owner (no second authority, no control-rotation
# writes, exponential / spring filters with clamped dt, Reduce Motion scales every new term).
#   State weights: DS_Cr (crouch), DS_Air (falling), traversal kind TravKind (written by BP_Sph_TravZone: 1 ladder/pole, 2 wall climb, 3 hang,
#     4 vault/obstacle, 5 ground acrobatics, 6 paired) -> DT_L / DT_Z / DT_Y deltas on top of the generic climb framing (ClimbA: CL_D / CL_Z).
#   Landing response: critically damped vertical spring (DS_LandZ) kicked by the fall speed of the last airborne frame (no shake, no rotation).
#   Lead room: pivot shifts toward the travel direction (DS_LeadR / DS_LeadF), fades out while the player moves the look input (DS_Look).
# --vars first, then run without arguments (one scoped edit), compile.
import sys
sys.path.insert(0, r'C:\Users\berat\Documents\Unreal Projects\sphirus_UE59\Tools\ClaudeUnreal_20261105'); import umcp; umcp.init(); umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
PA = '/Game/Sphirus/Player/Camera/AC_Sph_Camera'; BP = PA + '.AC_Sph_Camera'; BQ = chr(96)
def q(s): return s.replace("'", BQ)
if '--vars' in sys.argv:
    for n in ('DS_Cr', 'DS_Air', 'DS_Imp', 'DS_LandV', 'DS_LandZ', 'DS_Vz', 'DS_Look', 'DS_PYaw', 'DS_PPit', 'DS_LeadR', 'DS_LeadF', 'DT_L', 'DT_Z', 'DT_Y', 'DS_On'):
        print(n, str(T('BlueprintToolsets.BlueprintToolset.AddVariable', {'blueprint': {'refPath': BP}, 'name': n, 'typeName': 'float'}))[:70])
    for n in ('DS_WasAir', 'DS_LookNow'): print(n, str(T('BlueprintToolsets.BlueprintToolset.AddVariable', {'blueprint': {'refPath': BP}, 'name': n, 'typeName': 'bool'}))[:70])
    print('TravKind', str(T('BlueprintToolsets.BlueprintToolset.AddVariable', {'blueprint': {'refPath': BP}, 'name': 'TravKind', 'typeName': 'int'}))[:70])
    print('COMPILE', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:200]); sys.exit(0)
M = "'KismetMathLibrary."
OWN = "('Actor.Instigator' ('self.GetOwner' self))"; MC = "('Pawn.GetMovementComponent' %s)" % OWN; VEL = "('Actor.GetVelocity' %s)" % OWN; CR = "('Pawn.GetControlRotation' %s)" % OWN
DT = "(%sFClamp' DeltaSeconds 0.004 0.05)" % M
FALL = "('NavMovementComponent.IsFalling' %s)" % MC
RMH = "(%sSelectFloat' 0.5 1.0 ('self.ReduceMotion'))" % M; RMS = "(%sSelectFloat' 0.35 1.0 ('self.ReduceMotion'))" % M
def kind(vals):   # vals for kinds 1..6, 0 otherwise
    e = '0.0'
    for k in range(6, 0, -1): e = "(%sSelectFloat' %s %s (== ('self.TravKind') %d))" % (M, repr(float(vals[k - 1])), e, k)
    return e
def fi(var, target, rate): return "(set 'self.%s' (%sFInterpTo' ('self.%s') %s %s %s))" % (var, M, var, target, DT, rate)
LOOKRATE = "(/ (+ (%sAbs' (%sNormalizeAxis' (- (.yaw %s) ('self.DS_PYaw')))) (%sAbs' (%sNormalizeAxis' (- (.pitch %s) ('self.DS_PPit'))))) %s)" % (M, M, CR, M, M, CR, DT)
BLOCK = [
    fi('DS_Cr', "(%sSelectFloat' 1.0 0.0 ('NavMovementComponent.IsCrouching' %s))" % (M, MC), '4.0'),
    fi('DS_Air', "(%sSelectFloat' 1.0 0.0 %s)" % (M, FALL), '5.0'),
    "(set 'self.DS_Imp' (%sSelectFloat' (%sFClamp' (/ (* -1.0 ('self.DS_Vz')) 900.0) 0.0 1.0) 0.0 (and ('self.DS_WasAir') (not %s))))" % (M, M, FALL),
    "(set 'self.DS_LandV' (- (+ ('self.DS_LandV') (* (- (* ('self.DS_LandZ') -90.0) (* ('self.DS_LandV') 19.0)) %s)) (* ('self.DS_Imp') 160.0)))" % DT,
    "(set 'self.DS_LandZ' (%sFClamp' (+ ('self.DS_LandZ') (* ('self.DS_LandV') %s)) -14.0 6.0))" % (M, DT),
    "(set 'self.DS_Vz' (%sSelectFloat' (.z %s) ('self.DS_Vz') %s))" % (M, VEL, FALL),
    "(set 'self.DS_WasAir' %s)" % FALL,
    "(set 'self.DS_LookNow' (> %s 10.0))" % LOOKRATE,
    "(set 'self.DS_Look' (%sFInterpTo' ('self.DS_Look') (%sSelectFloat' 1.0 0.0 ('self.DS_LookNow')) %s (%sSelectFloat' 12.0 1.2 ('self.DS_LookNow'))))" % (M, M, DT, M),
    "(set 'self.DS_PYaw' (.yaw %s))" % CR,
    "(set 'self.DS_PPit' (.pitch %s))" % CR,
    fi('DS_LeadR', "(* (* (%sFClamp' (* (%sDot_VectorVector' %s ('self.RgtY')) 0.05) -14.0 14.0) (- 1.0 ('self.DS_Look'))) %s)" % (M, M, VEL, RMS), '2.5'),
    fi('DS_LeadF', "(* (* (%sFClamp' (* (%sDot_VectorVector' %s ('self.FwdY')) 0.03) -6.0 12.0) (- 1.0 ('self.DS_Look'))) %s)" % (M, M, VEL, RMS), '2.5'),
    fi('DT_L', kind([-10, 10, 5, -35, -10, 20]), "('self.CL_K')"),
    fi('DT_Z', kind([-15, -20, -50, -40, -40, -20]), "('self.CL_K')"),
    fi('DT_Y', kind([0.5, 0.4, 0.5, 0.0, 0.0, 0.3]), "('self.CL_K')"),
    "(set 'self.L' (+ ('self.L') (* (* (+ (+ (* ('self.DS_Cr') -22.0) (* ('self.DS_Air') 16.0)) ('self.DT_L')) %s) ('self.DS_On'))))" % RMH,
    "(set 'self.Z' (+ ('self.Z') (* (+ (* ('self.DT_Z') %s) (* ('self.DS_LandZ') %s)) ('self.DS_On'))))" % (RMH, RMS),
    "(set 'self.Y' (* ('self.Y') (- 1.0 (* ('self.DT_Y') ('self.DS_On')))))",
    "(set 'self.Pivot' (+ ('self.Pivot') (* (+ (* ('self.RgtY') ('self.DS_LeadR')) (* ('self.FwdY') ('self.DS_LeadF'))) ('self.DS_On'))))",
]
scope = 'EventGraph/self.ReceiveTick'
r = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': scope})
if isinstance(r.get('content'), str): print(str(r)[:600]); sys.exit(1)
rv = r['content']['returnValue']; d = rv['dsl']
if 'DS_LandZ' in d: print('CAM26 already'); sys.exit(0)
lines = [l for l in d.split('\n') if q("(set 'self.CamWant' ") in l]; assert len(lines) == 1; old = lines[0]; ind = old[:len(old) - len(old.lstrip())]
new = '\n'.join(ind + q(b) for b in BLOCK) + '\n' + old
if '--print' in sys.argv: print(new[:3000]); sys.exit(0)
r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rv['revision'], 'scope': scope, 'edits': [{'oldString': old, 'newString': new}]})
print('CAM26', 'ok' if not (isinstance(r2, dict) and r2.get('isError')) else str(r2)[:1500])
print('CAM26 COMPILE', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:300])

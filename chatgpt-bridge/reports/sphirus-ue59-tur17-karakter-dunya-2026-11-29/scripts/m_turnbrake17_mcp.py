# m_turnbrake17_mcp.py (MCP, in-memory): round 17 character - turn speed loss tied to speed and turn angle (user brief 2026-11-29:
# "Dönüşteki hız kaybı mevcut hız ve dönüş açısıyla ilişkili olsun"). Measured c17_turns: 90 deg key turns lost 27 % at walk (180 cm/s),
# 19 % at jog (410), 9-13 % at sprint (450-515) - INVERTED vs speed, because the GASP CalculateGroundFriction lowers sprint friction
# 5 -> 3 (the velocity rotates more slowly, so its magnitude shrinks less). 45 deg turns lost 1-4 % at every speed.
# Turn brake (on the ground, no montage): angle A between the horizontal velocity and the current input acceleration; for
# A in TB_A0..TB_A1 (ramping in) and fading out over 120..150 deg (reversals keep their own brake / reversal system), velocity *=
# 1 - min(0.5, dt * TB_K * w(A) * MapRange(speed, TB_V0..TB_V1 -> 0..1)). No stagger, no input delay.
import json, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'ClaudeUnreal_20261105')); import umcp; umcp.init()
umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
NL = chr(10); BQ = chr(96); PA = '/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player'; BP = PA + '.BP_HybridA_Player'
have = json.dumps(T('BlueprintToolsets.BlueprintToolset.ListVariables', {'blueprint': {'refPath': BP}}))
for n, ed in (('TB_A', 0), ('TB_K', 1), ('TB_A0', 1), ('TB_A1', 1), ('TB_V0', 1), ('TB_V1', 1)):
    if '"%s"' % n not in have:
        T('BlueprintToolsets.BlueprintToolset.AddVariable', {'blueprint': {'refPath': BP}, 'name': n, 'typeName': 'float'})
        if ed: T('BlueprintToolsets.BlueprintToolset.SetVariableInstanceEditable', {'blueprint': {'refPath': BP}, 'variableName': n, 'bInstanceEditable': True})
T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False})
def K(f): return BQ + 'KismetMathLibrary.' + f + BQ
def S(v): return '(' + BQ + 'self.' + v + BQ + ')'
def SET(v, e): return '(set ' + BQ + 'self.' + v + BQ + ' ' + e + ')'
DT = '(%s %s 0.004 0.05)' % (K('FClamp'), S('GR_PDt'))
CM = '(%sself.CharacterMovement%s)' % (BQ, BQ)
GND = '(%sNavMovementComponent.IsMovingOnGround%s %s)' % (BQ, BQ, CM)
MONT = '(%sAnimInstance.IsAnyMontagePlaying%s (%sSkeletalMeshComponent.GetAnimInstance%s (%sself.Mesh%s)))' % (BQ, BQ, BQ, BQ, BQ, BQ)
VEL = '(%sself.GetVelocity%s)' % (BQ, BQ)
SP = '(%s %s)' % (K('VSizeXY'), VEL)
ACC = '(%sCharacterMovementComponent.GetCurrentAcceleration%s %s)' % (BQ, BQ, CM)
r = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': ''}); rv = r['content']['returnValue']; L = rv['dsl'].split(NL)
if 'self.TB_K' + BQ in rv['dsl']: print('TURNBRAKE17 already'); sys.exit()
a = [x for x in L if x.strip().startswith(SET('TS_T', '')[:-2] + ' ')]; assert len(a) == 1; a = a[0]
W = '(* (%s %s %s %s 0.0 1.0) (%s %s 120.0 150.0 1.0 0.0))' % (K('MapRangeClamped'), S('TB_A'), S('TB_A0'), S('TB_A1'), K('MapRangeClamped'), S('TB_A'))
blk = ['  ' + SET('TB_A', '(%s (%s (%s (%s %s) (%s %s)) -1.0 1.0))' % (K('DegAcos'), K('FClamp'), K('Dot_VectorVector'), K('Normal2D'), VEL, K('Normal2D'), ACC)),
       '  (if (and (and %s (not %s)) (and (> %s %s) (> (%s %s) 1.0)))' % (GND, MONT, SP, S('TB_V0'), K('VSizeXY'), ACC),
       '    (set %sMovementComponent.Velocity%s (* %s (- 1.0 (%s 0.5 (* %s (* %s (* %s (%s %s %s %s 0.0 1.0))))))) %s))' % (
           BQ, BQ, VEL, K('FMin'), DT, S('TB_K'), W, K('MapRangeClamped'), SP, S('TB_V0'), S('TB_V1'), CM)]
r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rv['revision'], 'scope': '', 'edits': [{'oldString': a, 'newString': NL.join(blk) + NL + a}]})
print('TURNBRAKE17', 'ok' if not (isinstance(r2, dict) and r2.get('isError')) else str(r2)[:1500], str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:200])
r = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': ''}); print('VERIFY', r['content']['returnValue']['dsl'].count('self.TB_K' + BQ))

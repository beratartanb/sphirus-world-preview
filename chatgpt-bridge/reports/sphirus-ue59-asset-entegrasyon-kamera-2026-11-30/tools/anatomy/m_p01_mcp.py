# m_p01_mcp.py (2026-12-01, anatomy pass): BP_HybridA_Player - traversal ownership gate TZ_W (1 while Flying + a montage plays = zone / pack traversal).
# Measured (anat a0/a1/b2, Grid_Ladder): visible MetaHuman hands sit 12-14 cm off the driver hands in contact poses (FK arm retarget onto other
# proportions: +7 cm forward INTO the surface, +11.5 cm up) and the idle posture servo (PS_LocoK = 1 at zero speed) adds 5-7 cm more; the relaxed
# flat-hand overlay replaces the clip's grip fingers. During traversal the clip is the truth:
#   PS_LocoK target -> 0 (VI_* posture channels off), HandOpenW / HandGripW x (1 - TZ_W) (clip fingers),
#   LedgeTL / LedgeTR = driver hand (world), LedgeAL / LedgeAR >= TZ_W (existing ledge TwoBoneIK = the one owner of the visible hand position).
# Run with --vars first (adds TZ_W), then without arguments (scoped edits, one by one), compile at the end.
import sys
sys.path.insert(0, r'C:\Users\berat\Documents\Unreal Projects\sphirus_UE59\Tools\ClaudeUnreal_20261105'); import umcp; umcp.init(); umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
PA = '/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player'; BP = PA + '.BP_HybridA_Player'
BQ = chr(96)
def q(s): return s.replace("'", BQ)
if '--vars' in sys.argv:
    print('TZ_W', str(T('BlueprintToolsets.BlueprintToolset.AddVariable', {'blueprint': {'refPath': BP}, 'name': 'TZ_W', 'typeName': 'float'}))[:100])
    print('COMPILE', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:200]); sys.exit(0)
def sx_end(s, i):
    """index just after the s-expression starting at s[i]"""
    if s[i] != '(':
        j = i
        while j < len(s) and s[j] not in ' )': j += 1
        return j
    d = 0; j = i; ins = None
    while j < len(s):
        c = s[j]
        if ins:
            if c == ins and s[j - 1] != '\\': ins = None
        elif c in '"' + BQ: ins = c
        elif c == '(': d += 1
        elif c == ')':
            d -= 1
            if d == 0: return j + 1
        j += 1
    raise ValueError('unbalanced')
def value_span(line, head):
    i = line.index(head) + len(head); return i, sx_end(line, i)
TZ = q("(and ('NavMovementComponent.IsFlying' ('self.CharacterMovement')) ('AnimInstance.IsAnyMontagePlaying' ('SkeletalMeshComponent.GetAnimInstance' ('self.Mesh'))))")
ABP = "/Game/Sphirus/Player/GASP/ABP_Sph_Body_GASP."
def edit(scope, find, fn, mark):
    r = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': scope}); rv = r['content']['returnValue']; d = rv['dsl']
    lines = [l for l in d.split('\n') if find in l]
    assert len(lines) == 1, (scope, find, len(lines))
    old = lines[0]
    if mark in old: print('P01', find[-28:], 'already'); return
    new = fn(old)
    r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rv['revision'], 'scope': scope, 'edits': [{'oldString': old, 'newString': new}]})
    print('P01', find[-28:], 'ok' if not (isinstance(r2, dict) and r2.get('isError')) else str(r2)[:900])
def f_locok(l):
    head = q("(set 'self.PS_LocoK' ('KismetMathLibrary.FInterpTo' ('self.PS_LocoK') "); a, b = value_span(l, head); ind = l[:len(l) - len(l.lstrip())]
    tz = ind + q("(set 'self.TZ_W' ('KismetMathLibrary.FInterpTo' ('self.TZ_W') ('KismetMathLibrary.SelectFloat' 1.0 0.0 %s) ('KismetMathLibrary.FClamp' ('self.GR_PDt') 0.004 0.05) 12.0))") % TZ
    return tz + '\n' + l[:a] + q("('KismetMathLibrary.SelectFloat' 0.0 ") + l[a:b] + ' ' + TZ + ')' + l[b:]
def f_mul(name):
    def f(l):
        head = q("(set '%s%s' " % (ABP, name)); a, b = value_span(l, head)
        return l[:a] + q("(* (- 1.0 ('self.TZ_W')) ") + l[a:b] + ')' + l[b:]
    return f
def f_alpha(name, lh):
    def f(l):
        o = q("(set '%s%s' ('KismetMathLibrary.FMax' ('self.%s') " % (ABP, name, lh)); assert o in l
        return l.replace(o, q("(set '%s%s' ('KismetMathLibrary.FMax' ('KismetMathLibrary.FMax' ('self.TZ_W') ('self.%s')) " % (ABP, name, lh)), 1)
    return f
def f_target(name, bone):
    def f(l):
        head = q("(set '%s%s' " % (ABP, name)); a, b = value_span(l, head)
        return l[:a] + q("('KismetMathLibrary.SelectVector' ('SceneComponent.GetSocketLocation' ('self.Mesh') \"%s\") " % bone) + l[a:b] + q(" (> ('self.TZ_W') 0.02))") + l[b:]
    return f
edit('EventGraph/GR_Posture', q("(set 'self.PS_LocoK' "), f_locok, 'TZ_W')
edit('EventGraph/GR_Posture', q("(set '%sHandOpenW' " % ABP), f_mul('HandOpenW'), 'TZ_W')
edit('EventGraph/GR_Posture', q("(set '%sHandGripW' " % ABP), f_mul('HandGripW'), 'TZ_W')
edit('EventGraph/GR_Foot', q("(set '%sLedgeAL' " % ABP), f_alpha('LedgeAL', 'LH_AL'), 'TZ_W')
edit('EventGraph/GR_Foot', q("(set '%sLedgeAR' " % ABP), f_alpha('LedgeAR', 'LH_AR'), 'TZ_W')
edit('EventGraph/GR_Foot', q("(set '%sLedgeTL' " % ABP), f_target('LedgeTL', 'hand_l'), 'TZ_W')
edit('EventGraph/GR_Foot', q("(set '%sLedgeTR' " % ABP), f_target('LedgeTR', 'hand_r'), 'TZ_W')
print('P01 COMPILE', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:300])

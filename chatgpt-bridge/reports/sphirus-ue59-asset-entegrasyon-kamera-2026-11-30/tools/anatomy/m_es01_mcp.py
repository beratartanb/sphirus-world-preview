# m_es01_mcp.py (2026-12-01): EnviroSense on the MetaHuman WITHOUT anim-graph surgery.
# Facts (es_ctrl.dsl / es_handl.txt): BP_DT_Cpmt_HandSensingController is the brain (sensor array, sensable objects, traces) and does not touch any
# AnimInstance; the pack's hand AnimBlueprints only APPLY its result: TwoBoneIK effector = HitLocation + HandOffset (world), weight = IKAlpha while
# AllowAnimator*Hand (blend StartTime / StopTime), hand rotation = IKEffectorRotation (world).
# Bridge: the controller is a pawn component (SphEnviro, added through the SubobjectDataSubsystem); the pawn copies its result into the ONE visible
# hand applier that already exists in ABP_Sph_Body_GASP (LedgeTL/TR + LedgeAL/AR TwoBoneIK, PalmL/R + PalmAL/AR rotation, HandOpenW fingers).
# Priority per hand: traversal TZ_W > ledge hang LH_A* > EnviroSense ES_A* > own wall touch EN_* > crouch.
# --vars first; then run (edits one by one, slow: ~1-2 min each); compile at the end.
import sys
sys.path.insert(0, r'C:\Users\berat\Documents\Unreal Projects\sphirus_UE59\Tools\ClaudeUnreal_20261105'); import umcp; umcp.init(); umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
PA = '/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player'; BP = PA + '.BP_HybridA_Player'; BQ = chr(96)
ES = '/Game/DankestThings_EnviroSense/EnviroSense/EnviroSenseCore/'; CTRL = ES + 'Blueprints/BP_DT_Cpmt_HandSensingController'; IK = ES + 'Struct/F_DT_HandIKStruct'; SD = ES + 'Struct/F_DT_HandSensingDataStruct'
ABP = '/Game/Sphirus/Player/GASP/ABP_Sph_Body_GASP.'; M = "'KismetMathLibrary."
def q(s): return s.replace("'", BQ)
def P(*a): print(*a, flush=True)
if '--vars' in sys.argv:
    for n, t in (('ES_AL', 'float'), ('ES_AR', 'float'), ('ES_On', 'float'), ('ES_TL', 'Vector'), ('ES_TR', 'Vector'), ('ES_RL', 'Rotator'), ('ES_RR', 'Rotator')):
        P(n, str(T('BlueprintToolsets.BlueprintToolset.AddVariable', {'blueprint': {'refPath': BP}, 'name': n, 'typeName': t}))[:70])
    P('COMPILE', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:200]); sys.exit(0)
def sx_end(s, i):
    if s[i] != '(':
        j = i
        while j < len(s) and s[j] not in ' )': j += 1
        return j
    d = 0; j = i; ins = None
    while j < len(s):
        c = s[j]
        if ins:
            if c == ins: ins = None
        elif c in '"' + BQ: ins = c
        elif c == '(': d += 1
        elif c == ')':
            d -= 1
            if d == 0: return j + 1
        j += 1
    raise ValueError('unbalanced')
def edit(scope, find, fn, mark):
    r = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': scope})
    if isinstance(r.get('content'), str): P('READ FAIL', str(r)[:400]); sys.exit(1)
    rv = r['content']['returnValue']; d = rv['dsl']
    lines = [l for l in d.split('\n') if find in l]; assert len(lines) == 1, (scope, find, len(lines)); old = lines[0]
    if mark in old or (mark == 'ES_BLOCK' and 'self.ES_TL' + BQ + ' (' in d): P('ES01', find[-24:], 'already'); return
    new = fn(old)
    r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rv['revision'], 'scope': scope, 'edits': [{'oldString': old, 'newString': new}]})
    P('ES01', find[-24:], 'ok' if not (isinstance(r2, dict) and r2.get('isError')) else str(r2)[:1200])
def wrap(name, sel, es, side):
    cond = "(and (> ('self.ES_A%s') 0.02) (and (< ('self.TZ_W') 0.02) (< ('self.LH_A%s') 0.02)))" % (side, side)
    def f(l):
        head = q("(set '%s%s' " % (ABP, name)); a = l.index(head) + len(head); b = sx_end(l, a)
        return l[:a] + q("(%s%s' ('self.%s') " % (M, sel, es)) + l[a:b] + q(' ' + cond + ')') + l[b:]
    return f
DT = "(%sFClamp' ('self.GR_PDt') 0.004 0.05)" % M
def block(old):
    ind = old[:len(old) - len(old.lstrip())]; out = []
    for S, Sd in (('L', 'Left'), ('R', 'Right')):
        s = S.lower(); allow = "('%s.AllowAnimator%sHand' ('self.SphEnviro'))" % (CTRL, Sd)
        out += ["(bind (_esh%s _eso%s _esr%s) (break '%s' ('%s.%sHandIKStruct' ('self.SphEnviro'))))" % (s, s, s, IK, CTRL, Sd),
                "(bind (_ess%s _esp%s _esd%s _esa%s) (break '%s' ('%s.%sHandSensingDataStruct' ('self.SphEnviro'))))" % (s, s, s, s, SD, CTRL, Sd),
                "(set 'self.ES_A%s' (%sFInterpTo' ('self.ES_A%s') (%sSelectFloat' (* _esa%s ('self.ES_On')) 0.0 %s) %s (%sSelectFloat' (/ 3.0 (%sFMax' _ess%s 0.08)) (/ 3.0 (%sFMax' _esp%s 0.08)) %s)))" % (S, M, S, M, s, allow, DT, M, M, s, M, s, allow),
                "(set 'self.ES_T%s' (%sSelectVector' (+ _esh%s _eso%s) ('self.ES_T%s') %s))" % (S, M, s, s, S, allow),
                "(set 'self.ES_R%s' (%sSelectRotator' _esr%s ('self.ES_R%s') %s))" % (S, M, s, S, allow)]
    return '\n'.join(ind + q(x) for x in out) + '\n' + old
def openw(l):
    head = q("(set '%sHandOpenW' " % ABP); a = l.index(head) + len(head); b = sx_end(l, a)
    return l[:a] + q("(%sFMax' " % M) + l[a:b] + q(" (%sFMax' ('self.ES_AL') ('self.ES_AR')))" % M) + l[b:]
C = 'EventGraph/GR_Contact'; F = 'EventGraph/GR_Foot'
edit(C, q("(set '%sPalmR' " % ABP), block, 'ES_BLOCK')
edit(C, q("(set '%sPalmR' " % ABP), wrap('PalmR', 'SelectRotator', 'ES_RR', 'R'), 'self.ES_RR')
edit(C, q("(set '%sPalmL' " % ABP), wrap('PalmL', 'SelectRotator', 'ES_RL', 'L'), 'self.ES_RL')
edit(C, q("(set '%sPalmAR' " % ABP), wrap('PalmAR', 'SelectFloat', 'ES_AR', 'R'), 'self.ES_AR')
edit(C, q("(set '%sPalmAL' " % ABP), wrap('PalmAL', 'SelectFloat', 'ES_AL', 'L'), 'self.ES_AL')
edit(F, q("(set '%sLedgeTL' " % ABP), wrap('LedgeTL', 'SelectVector', 'ES_TL', 'L'), 'self.ES_TL')
edit(F, q("(set '%sLedgeTR' " % ABP), wrap('LedgeTR', 'SelectVector', 'ES_TR', 'R'), 'self.ES_TR')
edit(F, q("(set '%sLedgeAL' " % ABP), wrap('LedgeAL', 'SelectFloat', 'ES_AL', 'L'), 'self.ES_AL')
edit(F, q("(set '%sLedgeAR' " % ABP), wrap('LedgeAR', 'SelectFloat', 'ES_AR', 'R'), 'self.ES_AR')
edit('EventGraph/GR_Posture', q("(set '%sHandOpenW' " % ABP), openw, 'self.ES_AL')
P('ES01 COMPILE', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:300])

# m_p06_mcp.py (2026-12-01, visual pass): BP_HybridA_Player - grip finger pose during traversal, only while a hand is actually holding on.
# Before: finger overlays were 0 during traversal (clip fingers through the retarget = half-open, shapeless on a rung / ledge).
# TZ_Grip (0..1, written by the zone: bar / rung 1.0, ledge / pole 0.7 ...) x "a hand is planted" (the slower hand under 15..60 cm/s) -> TZ_GripW
# -> HandGripW (grip overlay = MetaHuman Hand Pack pose MH_HP_Grip). Free hands (walking off, flight phases) open again. --vars first.
import sys
sys.path.insert(0, r'C:\Users\berat\Documents\Unreal Projects\sphirus_UE59\Tools\ClaudeUnreal_20261105'); import umcp; umcp.init(); umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
PA = '/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player'; BP = PA + '.BP_HybridA_Player'; BQ = chr(96); ABP = '/Game/Sphirus/Player/GASP/ABP_Sph_Body_GASP.'
def q(s): return s.replace("'", BQ)
def P(*a): print(*a, flush=True)
def sx_end(s, i):
    d = 0; j = i; ins = None
    while j < len(s):
        c = s[j]
        if ins:
            if c == ins and s[j - 1] != chr(92): ins = None
        elif c in '"' + BQ: ins = c
        elif c == '(': d += 1
        elif c == ')':
            d -= 1
            if d == 0: return j + 1
        j += 1
    raise ValueError('unbalanced')
if '--vars' in sys.argv:
    for n in ('TZ_Grip', 'TZ_Spd', 'TZ_GripW'): P(n, str(T('BlueprintToolsets.BlueprintToolset.AddVariable', {'blueprint': {'refPath': BP}, 'name': n, 'typeName': 'float'}))[:70])
    P('COMPILE', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:200]); sys.exit(0)
def rd(S):
    r = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': S}); rv = r['content']['returnValue']; return rv['dsl'], rv['revision']
def wr(S, rev, old, new, tag):
    r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rev, 'scope': S, 'edits': [{'oldString': old, 'newString': new}]})
    P('P06', tag, 'ok' if not (isinstance(r2, dict) and r2.get('isError')) else str(r2)[:1200])
# 1. planted-hand weight, before the hand samples are updated
S = 'EventGraph/GR_Foot'; d, rev = rd(S)
if 'self.TZ_GripW' + BQ + ' (' in d: P('P06 foot already')
else:
    lines = [l for l in d.split(chr(10)) if q("(set 'self.TZ_XL' ") in l]; assert len(lines) == 1; old = lines[0]; ind = old[:len(old) - len(old.lstrip())]
    dt = "('KismetMathLibrary.FClamp' ('self.GR_PDt') 0.004 0.05)"
    def sp(s, X): return "(/ ('KismetMathLibrary.VSize' (- ('SceneComponent.GetSocketLocation' ('self.Mesh') " + chr(34) + "hand_%s" % s + chr(34) + ") ('self.TZ_H%s'))) %s)" % (X, dt)
    a = "(set 'self.TZ_Spd' ('KismetMathLibrary.FMin' %s %s))" % (sp('l', 'L'), sp('r', 'R'))
    b = "(set 'self.TZ_GripW' ('KismetMathLibrary.FInterpTo' ('self.TZ_GripW') (* (* ('self.TZ_Grip') ('self.TZ_W')) ('KismetMathLibrary.MapRangeClamped' ('self.TZ_Spd') 15.0 60.0 1.0 0.0)) %s 8.0))" % dt
    wr(S, rev, old, ind + q(a) + chr(10) + ind + q(b) + chr(10) + old, 'foot')
# 2. grip overlay weight
S = 'EventGraph/GR_Posture'; d, rev = rd(S); head = q("(set '%sHandGripW' " % ABP)
lines = [l for l in d.split(chr(10)) if head in l]; assert len(lines) == 1; old = lines[0]
if 'self.TZ_GripW' in old: P('P06 grip already')
else:
    a = old.index(head) + len(head); b = sx_end(old, a)
    wr(S, rev, old, old[:a] + q("('KismetMathLibrary.FMax' ('self.TZ_GripW') ") + old[a:b] + ')' + old[b:], 'grip')
P('P06 COMPILE', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:300])

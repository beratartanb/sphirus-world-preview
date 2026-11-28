# m_freehang15_mcp.py (MCP, in-memory): free hang instead of the braced frog pose (2026-11-28 user photos: hands floating over the edge,
# feet crossed, knees inside the wall). Measured (v51_hang): visible palms 32 cm out from the wall face and 7 cm over the top, knees 4-8 cm
# from the face (skin inside), both feet at the same lateral spot (the retargeted AAMS braced idle closes the feet to 0 cm).
# (1) clips: Braced FallToBracedIdle / Idle / Left / Right / StandDropToIdle -> SphL_ FreeHang FallToFreeHangIdle / Idle / MoveLeft /
#     MoveRight / DropToHang (w_freehang15);
# (2) ledge-hand IK in every hang (not only the braced route): GT_P / GT_N / GT_Top follow LG_P / LG_N while LG_State 1..2, the hang target
#     puts the hand LH_HangIn cm behind the edge on the top surface at GT_Top + LH_HangZ.
# Capsule offsets (LG_HandUp / LG_HandBack, HC_Fwd / HC_Down) are defaults (c_p7_defaults).
import json, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'ClaudeUnreal_20261105')); import umcp; umcp.init()
umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
NL = chr(10); BQ = chr(96); PA = '/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player'; BP = PA + '.BP_HybridA_Player'
have = json.dumps(T('BlueprintToolsets.BlueprintToolset.ListVariables', {'blueprint': {'refPath': BP}}))
for n in ('LH_HangIn', 'LH_HangZ', 'LG_HangIK'):
    if '"%s"' % n not in have:
        T('BlueprintToolsets.BlueprintToolset.AddVariable', {'blueprint': {'refPath': BP}, 'name': n, 'typeName': 'float'})
        T('BlueprintToolsets.BlueprintToolset.SetVariableInstanceEditable', {'blueprint': {'refPath': BP}, 'variableName': n, 'bInstanceEditable': True})
T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False})
r = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': ''}); rv = r['content']['returnValue']; dsl = rv['dsl']; L = dsl.split(NL)
if 'FreeHang_Idle' in dsl: print('FREEHANG already'); sys.exit()
def K(f): return BQ + 'KismetMathLibrary.' + f + BQ
def S(v): return '(' + BQ + 'self.' + v + BQ + ')'
def SET(v, e): return '(set ' + BQ + 'self.' + v + BQ + ' ' + e + ')'
D = '/Game/Sphirus/Player/Anim/Ledge/'
REP = {'SphL_AS_Ledge_Braced_FallToBracedIdle': 'SphL_AS_Ledge_FreeHang_FallToFreeHangIdle', 'SphL_AS_Ledge_Braced_Idle': 'SphL_AS_Ledge_FreeHang_Idle',
       'SphL_AS_Ledge_Braced_Right': 'SphL_AS_Ledge_FreeHang_MoveRight', 'SphL_AS_Ledge_Braced_Left': 'SphL_AS_Ledge_FreeHang_MoveLeft',
       'SphL_AS_Ledge_Braced_StandDropToIdle': 'SphL_AS_Ledge_FreeHang_DropToHang'}
edits = []; done = set()
for i, x in enumerate(L):
    y = x
    for a, b in REP.items():
        o = '"%s%s.%s"' % (D, a, a)
        if o in y: y = y.replace(o, '"%s%s.%s"' % (D, b, b))
    if y != x and x not in done:
        n = L.count(x)
        if n == 1: edits.append({'oldString': x, 'newString': y}); done.add(x)
        else:
            for j in [k for k, z in enumerate(L) if z == x]:
                edits.append({'oldString': L[j - 1] + NL + x, 'newString': L[j - 1] + NL + y})
            done.add(x)
print('clip edits', len(edits))
HANG = '(and (and (> %s 0.5) (< %s 2.5)) (>= %s %s))' % (S('LG_State'), S('LG_State'), S('LG_PT'), S('LG_PullT'))
OLDG = '(and ' + S('BR_Route') + ' (and (and (> ' + S('LG_State') + ' 0.5) (< ' + S('LG_State') + ' 2.5)) (>= ' + S('LG_PT') + ' ' + S('LG_PullT') + ')))'
NEWG = '(and (or %s (> %s 0.5)) %s)' % (S('BR_Route'), S('LG_HangIK'), HANG)
# LH_AL / LH_AR weights: hang weight without the braced-route requirement
for v in ('LH_AL', 'LH_AR'):
    a = [i for i, x in enumerate(L) if x.strip().startswith('(set ' + BQ + 'self.' + v + BQ + ' ')]; assert len(a) == 1, (v, a)
    x = L[a[0]]; assert x.count(OLDG) == 1, (v, x.count(OLDG)); edits.append({'oldString': x, 'newString': x.replace(OLDG, NEWG)})
# LH_TL / LH_TR targets: hang branch = hand on the top surface LH_HangIn behind the edge at GT_Top + LH_HangZ
for v, b in (('LH_TL', 'hand_l'), ('LH_TR', 'hand_r')):
    a = [i for i, x in enumerate(L) if x.strip().startswith('(set ' + BQ + 'self.' + v + BQ + ' ')]; assert len(a) == 1, (v, a)
    x = L[a[0]]; ind = x[:len(x) - len(x.lstrip())]; assert x.count(OLDG) == 1, (v, x.count(OLDG))
    H = '(%sSceneComponent.GetSocketLocation%s (%sself.Mesh%s) "%s")' % (BQ, BQ, BQ, BQ, b)
    N2 = '(%s (.x %s) (.y %s))' % (K('MakeVector'), S('GT_N'), S('GT_N'))
    E = '(%s (.x %s) (.y %s) %s)' % (K('MakeVector'), S('GT_P'), S('GT_P'), S('GT_Top'))
    DOT = '(%s (- %s %s) %s)' % (K('Dot_VectorVector'), H, E, N2)
    HT = '(+ (- %s (* %s (+ %s %s))) (%s 0.0 0.0 (- (+ %s %s) (.z %s))))' % (H, N2, DOT, S('LH_HangIn'), K('MakeVector'), S('GT_Top'), S('LH_HangZ'), H)
    hang_set = ind + SET(v, '(%s %s (%sself.%s%s) %s)' % (K('SelectVector'), HT, BQ, v, BQ, NEWG))
    edits.append({'oldString': x, 'newString': x + NL + hang_set})
# GT_* follow the hang ledge (before the LH lines)
a = [i for i, x in enumerate(L) if x.strip().startswith('(set ' + BQ + 'self.LH_TL' + BQ + ' ')][0]
x = L[a]; ind = x[:len(x) - len(x.lstrip())]
sync = [ind + '(if (and (and (> %s 0.5) (< %s 2.5)) (not %s))' % (S('LG_State'), S('LG_State'), S('BR_Route')),
        ind + '  ' + SET('GT_N', '(%s (.x %s) (.y %s))' % (K('MakeVector'), S('LG_N'), S('LG_N'))),
        ind + '  ' + SET('GT_P', '(%s (+ (.x %s) (* (.x %s) 12.0)) (+ (.y %s) (* (.y %s) 12.0)) (.z %s))' % (K('MakeVector'), S('LG_P'), S('LG_N'), S('LG_P'), S('LG_N'), S('LG_P'))),
        ind + '  ' + SET('GT_Top', '(.z %s)' % S('LG_P')) + ')']
# merge with the LH_TL edit (same anchor line)
for e in edits:
    if e['oldString'] == x: e['newString'] = NL.join(sync) + NL + e['newString']
r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rv['revision'], 'scope': '', 'edits': edits})
print('FREEHANG', 'ok' if not (isinstance(r2, dict) and r2.get('isError')) else str(r2)[:3000], str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:300])

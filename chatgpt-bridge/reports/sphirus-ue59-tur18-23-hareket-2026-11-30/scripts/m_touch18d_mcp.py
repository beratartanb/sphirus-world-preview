# m_touch18d_mcp.py (MCP, in-memory, ONE read + ONE batched edit right after a relaunch): user 2026-11-29 on the touch layer: "el duvara
# dokunduğunda dirsek kol arkaya bükülüyor, belirli yakınlıkta veya açıda kolun tersine düşecekse bu dokunmayı gerçekleştirmesin, yürürken
# ... kolu çok daha düz parmak uçları ile yumuşak şekilde değsin".
#  (1) reach window: the touch alpha is 0 when the wrist target is closer to the visible shoulder than EN_RMin (a bent arm -> TwoBoneIK
#      elbow flip) or lies behind the shoulder plane (dot(target dir, actor forward) < EN_Back);
#  (2) walking -> fingertip mode (EN_P target = max(distance tip, speed 30..90 cm/s)) with the fingertip wrist offset (straight arm).
import json, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'ClaudeUnreal_20261105')); import umcp; umcp.init()
umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
NL = chr(10); BQ = chr(96); PA = '/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player'; BP = PA + '.BP_HybridA_Player'
have = json.dumps(T('BlueprintToolsets.BlueprintToolset.ListVariables', {'blueprint': {'refPath': BP}}))
for n in ('EN_RMin', 'EN_Back'):
    if '"%s"' % n not in have:
        T('BlueprintToolsets.BlueprintToolset.AddVariable', {'blueprint': {'refPath': BP}, 'name': n, 'typeName': 'float'})
        T('BlueprintToolsets.BlueprintToolset.SetVariableInstanceEditable', {'blueprint': {'refPath': BP}, 'variableName': n, 'bInstanceEditable': True})
T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False})
def K(f): return BQ + 'KismetMathLibrary.' + f + BQ
def S(v): return '(' + BQ + 'self.' + v + BQ + ')'
def MR(x, a, b, c, d): return '(%s %s %s %s %s %s)' % (K('MapRangeClamped'), x, a, b, c, d)
SP = '(%s (%sself.GetVelocity%s))' % (K('VSizeXY'), BQ, BQ); FWD = '(%sself.GetActorForwardVector%s)' % (BQ, BQ)
def SOCK(b): return '(%sSceneComponent.GetSocketLocation%s (%sself.Manny%s) "%s")' % (BQ, BQ, BQ, BQ, b)
rv = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': ''})['content']['returnValue']; L = rv['dsl'].split(NL)
if 'self.EN_RMin' + BQ in rv['dsl']: print('TOUCH18D already'); sys.exit()
edits = []
for s, up in (('L', 'upperarm_l'), ('R', 'upperarm_r')):
    a = [x for x in L if x.strip().startswith('(set ' + BQ + 'self.EN_A' + s + BQ + ' (')]; assert len(a) == 1; a = a[0]
    rel = '(- %s %s)' % (S('EN_T' + s), SOCK(up))
    win = '(* %s (%s 1.0 0.0 (> (%s (%s %s) %s) %s)))' % (MR('(%s %s)' % (K('VSize'), rel), '(- %s 5.0)' % S('EN_RMin'), S('EN_RMin'), '0.0', '1.0'),
                                                    K('SelectFloat'), K('Dot_VectorVector'), K('Normal'), rel, FWD, S('EN_Back'))
    old = '(' + BQ + 'KismetMathLibrary.FInterpTo' + BQ + ' (' + BQ + 'self.EN_A' + s + BQ + ') '; assert a.count(old) == 1
    i0 = a.index(old) + len(old); d = 0
    for k in range(i0, len(a)):
        if a[k] == '(': d += 1
        elif a[k] == ')':
            d -= 1
            if d == 0: break
    tgt = a[i0:k + 1]
    edits.append({'oldString': a, 'newString': a[:i0] + '(* %s %s)' % (tgt, win) + a[k + 1:]})
    p = [x for x in L if x.strip().startswith('(set ' + BQ + 'self.EN_P' + s + BQ + ' (')]; assert len(p) == 1; p = p[0]
    oldp = '(' + BQ + 'KismetMathLibrary.FInterpTo' + BQ + ' (' + BQ + 'self.EN_P' + s + BQ + ') '; assert p.count(oldp) == 1
    i0 = p.index(oldp) + len(oldp); d = 0
    for k in range(i0, len(p)):
        if p[k] == '(': d += 1
        elif p[k] == ')':
            d -= 1
            if d == 0: break
    edits.append({'oldString': p, 'newString': p[:i0] + '(%s %s %s)' % (K('FMax'), p[i0:k + 1], MR(SP, '30.0', '90.0', '0.0', '1.0')) + p[k + 1:]})
    t = [x for x in L if x.strip().startswith('(set ' + BQ + 'self.EN_T' + s + BQ + ' (')]; assert len(t) == 1; t = t[0]
    # wrist offset follows the (speed-forced) fingertip weight EN_P instead of the raw distance test
    tip_old = MR(S('EN_D' + s), S('EN_Palm'), '(+ %s 6.0)' % S('EN_Palm'), '0.0', '1.0'); assert t.count(tip_old) >= 1, 'tip expr'
    edits.append({'oldString': t, 'newString': t.replace(tip_old, S('EN_P' + s))})
for e in edits: assert rv['dsl'].count(e['oldString']) == 1, e['oldString'][:90]
r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rv['revision'], 'scope': '', 'edits': edits})
print('EDIT', len(edits), 'ok' if not (isinstance(r2, dict) and r2.get('isError')) else str(r2)[:1500])
print('TOUCH18D', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:200])

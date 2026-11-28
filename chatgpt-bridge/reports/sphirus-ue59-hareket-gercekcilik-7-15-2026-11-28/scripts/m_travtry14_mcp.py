# m_travtry14_mcp.py (MCP, in-memory): wall-climb trigger (2026-11-28, user: "duvara ayağıyla bir adım tırmanıp gerisini tutunma ... duvara
# yaklaşınca zıplayıp tutunmaya çalışma falan yok, denk gelmesi çok zor ve uzun sürüyor, ve devamında anlamsız hareketler olursa karakter
# kolu bacağı kırılıyormuş gibi oluyor").
# (1) the traversal check moves out of IA_Sph_Jump into a custom event GR_TravTry (same code), so it can be re-run;
# (2) jump buffer: a jump pressed while running at a reachable wall that is still beyond the window arms TR_Pend (TR_PendT s) instead of
#     jumping; ReceiveTick re-runs GR_TravTry each grounded frame until the wall enters the window (climb starts) or the time runs out;
# (3) window by speed: MapRange(TR_SpPk 0..TR_SpB -> TR_DA..TR_DB) (was 0..300 -> 110..260), capsule trace reaches TR_Look, height TR_HMax;
# (4) the standing leg-over (MC) only below MC_MaxSp: run-ups take the GASP run climb (foot on the wall, then the grab);
# (5) TR_Fail returns to true after TR_GndT > 0.25 s on the ground: the ledge-hand IK (gated on not TR_Fail + flying) can no longer pull
#     the arms to an old ledge during later flying moves (drop-to-hang, step-up).
import json, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'ClaudeUnreal_20261105')); import umcp; umcp.init()
umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
NL = chr(10); BQ = chr(96); PA = '/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player'; BP = PA + '.BP_HybridA_Player'
have = json.dumps(T('BlueprintToolsets.BlueprintToolset.ListVariables', {'blueprint': {'refPath': BP}}))
for n, ed in (('TR_Pend', 0), ('TR_GndT', 0), ('TR_DA', 1), ('TR_DB', 1), ('TR_SpB', 1), ('TR_HMax', 1), ('TR_Look', 1), ('TR_PendT', 1),
              ('TR_PendSp', 1), ('MC_MaxSp', 1)):
    if '"%s"' % n not in have:
        T('BlueprintToolsets.BlueprintToolset.AddVariable', {'blueprint': {'refPath': BP}, 'name': n, 'typeName': 'float'})
        if ed: T('BlueprintToolsets.BlueprintToolset.SetVariableInstanceEditable', {'blueprint': {'refPath': BP}, 'variableName': n, 'bInstanceEditable': True})
T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False})
r = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': ''}); rv = r['content']['returnValue']; L = rv['dsl'].split(NL)
if any('GR_TravTry' in x for x in L): print('TRAVTRY already'); sys.exit()
def K(f): return BQ + 'KismetMathLibrary.' + f + BQ
def S(v): return '(' + BQ + 'self.' + v + BQ + ')'
def SET(v, e): return '(set ' + BQ + 'self.' + v + BQ + ' ' + e + ')'
SP = '(%s (%sself.GetVelocity%s))' % (K('VSizeXY'), BQ, BQ)
GND = '(%sNavMovementComponent.IsMovingOnGround%s (%sself.CharacterMovement%s))' % (BQ, BQ, BQ, BQ)
# --- locate the traversal block inside IA_Sph_Jump
j = [i for i, x in enumerate(L) if x.startswith('(event ' + BQ + 'EnhancedInput|/Game/Sphirus/Player/Input/IA_Sph_Jump' + BQ)]; assert len(j) == 1
a = [i for i in range(j[0], j[0] + 40) if L[i].strip().endswith('(> ' + S('TR_On') + ' 0.5))') and L[i].strip().startswith('(if ')]; assert len(a) == 1, a
a = a[0]
b = [i for i in range(a, a + 400) if L[i].strip().startswith('(if ') and L[i].strip().endswith('(' + BQ + 'self.TR_Fail' + BQ + '))')]; assert len(b) == 1, b
b = b[0]; blk = L[a:b]; assert blk[-1].strip() == '(set ' + BQ + 'self.TR_Fail' + BQ + ' false)))', blk[-1]
txt = NL.join(blk)
WOLD = '(%s %s 0.0 300.0 110.0 260.0)' % (K('MapRangeClamped'), S('TR_SpPk')); assert txt.count(WOLD) == 4, txt.count(WOLD)
WNEW = '(%s %s 0.0 %s %s %s)' % (K('MapRangeClamped'), S('TR_SpPk'), S('TR_SpB'), S('TR_DA'), S('TR_DB'))
# capsule trace (first line with the window) reaches TR_Look; the selection condition keeps the speed window
ci = [k for k, x in enumerate(blk) if WOLD in x]; assert len(ci) == 2 and blk[ci[0]].count(WOLD) == 3, [blk[k].count(WOLD) for k in ci]
blk[ci[0]] = blk[ci[0]].replace(WOLD, S('TR_Look')); blk[ci[1]] = blk[ci[1]].replace(WOLD, WNEW)
h = [k for k, x in enumerate(blk) if x.strip() == '(elif (<= ' + S('GT_H') + ' 260.0)']; assert len(h) == 1
blk[h[0]] = blk[h[0]].replace(' 260.0)', ' ' + S('TR_HMax') + ')')
# pending arm right after the kind selection (the line that closes it)
e = [k for k, x in enumerate(blk) if x.strip() == '(set ' + BQ + 'self.TR_Kind' + BQ + ' 4.0)))))']; assert len(e) == 1
ind = blk[e[0] + 1][:len(blk[e[0] + 1]) - len(blk[e[0] + 1].lstrip())]
arm = (ind + '(if (and (and (and (<= %s 0.0) (== %s 0.0)) (and (and %s %s) (and (> %s 35.0) (<= %s %s)))) (and (> %s %s) (< %s %s)))' %
       (S('TR_Pend'), S('TR_Kind'), S('GT_Ok'), S('GT_Room'), S('GT_H'), S('GT_H'), S('TR_HMax'), SP, S('TR_PendSp'), S('GT_Dist'), S('TR_Look'))
       + NL + ind + '  ' + SET('TR_Pend', S('TR_PendT')) + ')')
blk.insert(e[0] + 1, arm)
# MC leg-over only when slow
mo = '(if (and (and (== %s 4.0) (> %s 0.5)) (< %s %s))' % (S('TR_Kind'), S('MC_On'), S('GT_Dist'), S('BR_DMax'))
m = [k for k, x in enumerate(blk) if x.strip() == mo]; assert len(m) == 1
blk[m[0]] = blk[m[0]].replace(mo, '(if (and (and (and (== %s 4.0) (> %s 0.5)) (< %s %s)) (< %s %s))' % (S('TR_Kind'), S('MC_On'), S('GT_Dist'), S('BR_DMax'), SP, S('MC_MaxSp')))
# new event text (dedent 2)
ev = ['(event ' + BQ + 'GR_TravTry' + BQ] + [x[2:] if x.startswith('    ') else x for x in blk]
ev[-1] = ev[-1] + ')'
edits = []
pre = '    ' + SET('TR_Pend', '0.0') + NL + '    (' + BQ + 'self.GR_TravTry' + BQ + ')' + NL + '    (if (not ' + S('TR_Fail') + ')' + NL + '      ' + SET('TR_Pend', '0.0') + ')'
gate_old = L[b]; gate_new = gate_old.replace('(' + BQ + 'self.TR_Fail' + BQ + '))', '(and ' + S('TR_Fail') + ' (<= ' + S('TR_Pend') + ' 0.0)))'); assert gate_new != gate_old
edits.append({'oldString': NL.join(L[a:b + 1]), 'newString': pre + NL + gate_new})
# tick: TR_Fail ground reset + pending re-check (after the TR_SpPk line)
t = [i for i, x in enumerate(L) if x.strip().startswith(SET('TR_SpPk', '')[:-1])]; assert len(t) == 1
x = L[t[0]]; ti = x[:len(x) - len(x.lstrip())]
tk = [ti + SET('TR_GndT', '(%s (+ %s DeltaSeconds) 0.0 %s)' % (K('SelectFloat'), S('TR_GndT'), GND)),
      ti + '(if (> %s 0.25)' % S('TR_GndT'), ti + '  ' + SET('TR_Fail', 'true') + ')',
      ti + '(if (> %s 0.0)' % S('TR_Pend'), ti + '  ' + SET('TR_Pend', '(- %s DeltaSeconds)' % S('TR_Pend')),
      ti + '  (if (and (> %s 0.0) (and %s (and (< %s 0.5) (< %s 0.5))))' % (S('TR_Pend'), GND, S('LG_State'), S('FL_State')),
      ti + '    ' + SET('TR_Fail', 'true'), ti + '    (' + BQ + 'self.GR_TravTry' + BQ + ')',
      ti + '    (if (not %s)' % S('TR_Fail'), ti + '      ' + SET('TR_Pend', '0.0') + ')))']
edits.append({'oldString': L[t[0] - 1] + NL + x, 'newString': L[t[0] - 1] + NL + x + NL + NL.join(tk)})
g = [i for i, x in enumerate(L) if x.startswith('(event ' + BQ + 'GR_RotRatePre' + BQ)]; assert len(g) == 1
edits.append({'oldString': L[g[0]], 'newString': NL.join(ev) + NL + NL + L[g[0]]})
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'Saved', 'UE59Work', 'ref13', 'travtry_ev.txt'), 'w', encoding='utf8').write(NL.join(ev) + NL + '----' + NL + NL.join(tk) + NL + '----' + NL + pre + NL + gate_new)
r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rv['revision'], 'scope': '', 'edits': edits})
print('TRAVTRY', 'ok' if not (isinstance(r2, dict) and r2.get('isError')) else str(r2)[:3000], str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:300])

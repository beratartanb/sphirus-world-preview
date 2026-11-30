# m_t01_mcp.py (MCP, in-memory; --offline = dry run): 2026-12-01 user "bizimkileri iptal et, yenilerini kendi mantıkları ile geçir, bizim
# atlama/zıplama animasyonları ile karıştırma, denediklerimizi sil". GR_TravTry now dispatches ONLY through AC_Sph_Traversal (GASP traversal
# contract: FrontLedge/BackFloor warps, 'attach' warp point) with the new pack montages (/Game/Sphirus/Player/Traversal/Montages):
#   TR 2 (thin, floor behind, <=130): AM_Sph_Vault_Window_Run (TR_SpPk > 250) / AM_Sph_Vault_Window_Idle   (Parkour Animation Set Vol 2)
#   TR 3, TR 4 <= 200 (ledge with room): AM_Sph_Climb_170 (GT_H > 120) / AM_Sph_StepUp_100                (Ultimate Traversal)
# StartTime per montage = clamp(t_top - dist / v_approach) (clip's own contact time and approach speed).
# DELETED: JU (jump-up mantle + offset), MS (mantle step + offset), MC (mantle climb + offset), BR (jump-to-hang, Unarmed), GC (GASP climb).
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'ClaudeUnreal_20261105')); import umcp; umcp.init(); umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
NL = chr(10); BQ = chr(96); PA = '/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player'; BP = PA + '.BP_HybridA_Player'
K = lambda f: BQ + 'KismetMathLibrary.' + f + BQ; S = lambda v: '(%sself.%s%s)' % (BQ, v, BQ)
M = '/Game/Sphirus/Player/Traversal/Montages/'
MP = lambda n: '"%s%s.%s"' % (M, n, n)
rv = T('BlueprintDslToolset.BlueprintDslToolset.Read'.replace('BlueprintDslToolset.BlueprintDslToolset', 'BlueprintToolsets.BlueprintDslToolset'), {'assetPath': PA, 'scope': ''})['content']['returnValue']
d = rv['dsl']; L = d.split(NL)
i0 = next(i for i, x in enumerate(L) if x.startswith('(event %sGR_TravTry%s' % (BQ, BQ))); i1 = next(i for i in range(i0 + 1, len(L)) if L[i].startswith('(event '))
if 'AM_Sph_Vault_Window_Run' in '\n'.join(L[i0:i1]): print('T01 already'); sys.exit()
def stmt(start_pred):
    """Return (first, last) line indexes of the statement whose first line matches start_pred inside GR_TravTry (paren-balanced)."""
    s = next(i for i in range(i0, i1) if start_pred(L[i])); dep = 0
    for j in range(s, i1):
        for ch in L[j]:
            dep += 1 if ch == '(' else -1 if ch == ')' else 0
        if dep <= 0: return s, j, -dep
    raise RuntimeError('unbalanced')
blocks = {
 'JU1': lambda x: x.strip().startswith('(if (and (and (> %s 0.5) (and %s' % (S('JU_On'), S('GT_Ok'))),
 'JU2': lambda x: x.strip().startswith('(if (and (and (> %s 0.5) (> %s %s))' % (S('JU_On'), S('GT_H'), S('JU_HMax'))),
 'MS': lambda x: x.strip().startswith('(if (and (and (and (> %s 0.5) %s)' % (S('MS_On'), S('GT_Ok'))),
 'MC': lambda x: x.strip().startswith('(if (and (and (and (== %s 4.0) (and (> %s 0.5)' % (S('TR_Kind'), S('MC_On'))),
 'BR': lambda x: x.strip().startswith('(if (and (and (== %s 4.0) (> %s 0.5))' % (S('TR_Kind'), S('BR_On'))),
 'GC': lambda x: x.strip().startswith('(if (and (== %s 4.0) (> %s 0.5))' % (S('TR_Kind'), S('GC_On'))),
}
spans = {k: stmt(p) for k, p in blocks.items()}
surplus = {k: v[2] for k, v in spans.items()}; spans = {k: v[:2] for k, v in spans.items()}
# new montage + start time for TR2 / TR3 lines
tr2 = stmt(lambda x: x.strip() == '(if (== %s 2.0)' % S('TR_Kind'))[:2]
tr3 = stmt(lambda x: x.strip() == '(if (== %s 3.0)' % S('TR_Kind'))[:2]
DIST = '(%s (- (%s (.x %s) (.y %s)) (%s (.x (%sself.K2_GetActorLocation%s)) (.y (%sself.K2_GetActorLocation%s)))))' % (K('VSizeXY'), K('MakeVector'), S('GT_P'), S('GT_P'), K('MakeVector'), BQ, BQ, BQ, BQ)
def start_expr(fast_cond, ta, va, tb, vb, capa, capb):
    sel = '(%s (+ (* %s %r) %r) (+ (* %s %r) %r) %s)' % (K('SelectFloat'), DIST, -1.0 / va, ta, DIST, -1.0 / vb, tb, fast_cond)
    cap = '(%s %r %r %s)' % (K('SelectFloat'), capa, capb, fast_cond)
    return '(* %s (%s %s 0.0 %s))' % (S('TR_StK'), K('FClamp'), sel, cap)
FAST = '(> %s 250.0)' % S('TR_SpPk'); TALL = '(> %s 120.0)' % S('GT_H')
new_lines = {}
for (a, b), mont, st in ((tr2, '(%s %s %s %s)' % (K('SelectObject'), MP('AM_Sph_Vault_Window_Run'), MP('AM_Sph_Vault_Window_Idle'), FAST), start_expr(FAST, 0.4, 590.0, 0.367, 240.0, 0.25, 0.22)),
                        (tr3, '(%s %s %s %s)' % (K('SelectObject'), MP('AM_Sph_Climb_170'), MP('AM_Sph_StepUp_100'), TALL), start_expr(TALL, 1.0, 300.0, 1.93, 60.0, 0.6, 1.2))):
    blk = L[a:b + 1]
    bind = blk[1]; p = bind.index('(cast %sAnimMontage%s ' % (BQ, BQ)) + len('(cast %sAnimMontage%s ' % (BQ, BQ))
    blk[1] = bind[:p] + mont + '))'
    sm = blk[2]; k0 = sm.index(':%sStartTime%s ' % (BQ, BQ)) + len(':%sStartTime%s ' % (BQ, BQ)); k1 = sm.index(' :%sPlayRate%s' % (BQ, BQ))
    blk[2] = sm[:k0] + st + sm[k1:]
    new_lines[(a, b)] = blk
# TR3 branch also takes TR 4 up to 200 cm
a3, b3 = tr3; new_lines[(a3, b3)][0] = new_lines[(a3, b3)][0].replace('(if (== %s 3.0)' % S('TR_Kind'), '(if (or (== %s 3.0) (and (== %s 4.0) (<= %s 200.0)))' % (S('TR_Kind'), S('TR_Kind'), S('GT_H')))
edits = []
for (a, b), blk in new_lines.items():
    edits.append({'oldString': NL.join(L[a:b + 1]), 'newString': NL.join(blk)})
for k, (a, b) in spans.items():
    keep = ('    ' + ')' * surplus[k] + NL) if surplus[k] > 0 else ''
    edits.append({'oldString': NL.join(L[a:b + 1]) + NL, 'newString': keep})
for e in edits: assert d.count(e['oldString']) == 1, e['oldString'][:120]
if '--offline' in sys.argv:
    print('surplus', surplus); print('spans', {k: (a - i0, b - i0) for k, (a, b) in spans.items()}, 'tr2', (tr2[0] - i0, tr2[1] - i0), 'tr3', (tr3[0] - i0, tr3[1] - i0))
    for (a, b), blk in new_lines.items(): print('NEW', blk[0][:140]); print('   ', blk[1][-260:]); print('   ', blk[2][blk[2].index('StartTime'):][:420])
    sys.exit()
r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rv['revision'], 'scope': '', 'edits': edits})
print('EDIT', 'ok' if not (isinstance(r2, dict) and r2.get('isError')) else str(r2)[:1500])
print('T01', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:300])

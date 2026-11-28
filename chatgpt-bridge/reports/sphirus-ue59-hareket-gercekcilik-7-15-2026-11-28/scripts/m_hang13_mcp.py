# m_hang13_mcp.py (MCP, in-memory): hang upgrades (2026-11-28, user: "gerçekçilik katacak, ekstra hareketler ... karakterimizin hareket
# diline uyduğu şekilde ekle"). (1) SHIMMY: in the braced hang (LG_State 2) a sideways input (|dot(input, right)| > 0.5, forward < 0.5)
# moves along the ledge with SphL Braced_Left / Braced_Right (root motion ~67 cm, hands and feet step in turn) if a top surface continues
# 70 cm to that side at the same height (+-12 cm); Idle loop again after 1.25 s; no climb / drop meanwhile. (2) LEG-HOOK CLIMB: the hang
# climb plays SphL FreeHang_Mantle (left leg hooked onto the top, diagonal roll-up) instead of the two-arm Braced_Mantle the user rejected;
# the free-hang start pose hangs HC_Down cm lower and HC_Fwd cm closer than the braced pose -> world offset spread over the first HC_W s;
# climb end after 1.8 s / HC_Rate (LG_EndT).
import json, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'ClaudeUnreal_20261105')); import umcp; umcp.init()
umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
NL = chr(10); PA = '/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player'; BP = PA + '.BP_HybridA_Player'
have = json.dumps(T('BlueprintToolsets.BlueprintToolset.ListVariables', {'blueprint': {'refPath': BP}}))
for n, ty, ed in (('LG_S2', 'float', 0), ('LG_ShT', 'float', 0), ('HC_On', 'float', 1), ('HC_Fwd', 'float', 1), ('HC_Down', 'float', 1), ('HC_W', 'float', 1), ('HC_Rate', 'float', 1),
                  ('HC_St', 'float', 0), ('HC_D', 'Vector', 0), ('LG_EndT', 'float', 0), ('SH_On2', 'float', 1)):
    if '"%s"' % n not in have:
        T('BlueprintToolsets.BlueprintToolset.AddVariable', {'blueprint': {'refPath': BP}, 'name': n, 'typeName': ty})
        if ed: T('BlueprintToolsets.BlueprintToolset.SetVariableInstanceEditable', {'blueprint': {'refPath': BP}, 'variableName': n, 'bInstanceEditable': True})
T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False})
r = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': ''}); rv = r['content']['returnValue']; L = rv['dsl'].split(NL)
if any('LG_ShT`' in x for x in L): print('HANG13 already'); sys.exit()
BQ = chr(96)
def K(f): return BQ + 'KismetMathLibrary.' + f + BQ
AI = '(' + BQ + 'SkeletalMeshComponent.GetAnimInstance' + BQ + ' (' + BQ + 'self.Mesh' + BQ + '))'
def CL(n): return '"/Game/Sphirus/Player/Anim/Ledge/SphL_AS_%s.SphL_AS_%s"' % (n, n)
def S(v): return '(' + BQ + 'self.' + v + BQ + ')'
PLAY = '(' + BQ + 'AnimInstance.PlaySlotAnimationAsDynamicMontage' + BQ + ' %s %s "DefaultSlot" %s %s %s %s -1.0 0.0)'
RV = '(' + BQ + 'self.GetActorRightVector' + BQ + ' self)'
IMP = lambda h, f: '(' + BQ + '.' + f + BQ + ' (' + BQ + 'GameplayStatics.BreakHitResult' + BQ + ' ' + h + '))'
edits = []
a = [i for i, x in enumerate(L) if x.strip().startswith('(set ' + BQ + 'self.LG_N2' + BQ + ' ')]; assert len(a) == 1
x = L[a[0]]; ind = x[:len(x) - len(x.lstrip())]; i2 = ind + '  '; i3 = ind + '    '; i4 = ind + '      '
SD = '(* %s (* (%s %s) 70.0))' % (RV, K('SignOfFloat'), S('LG_S2'))
sh = [ind + '(set %sself.LG_S2%s (%s %s %s))' % (BQ, BQ, K('Dot_VectorVector'), S('GR_RawIn'), RV),
 ind + '(if (> %s 0.0)' % S('LG_ShT'),
 i2 + '(set %sself.LG_ShT%s (- %s DeltaSeconds))' % (BQ, BQ, S('LG_ShT')),
 i2 + '(if (<= %s 0.0)' % S('LG_ShT'),
 i3 + PLAY % (AI, CL('Ledge_Braced_Idle'), '0.2', '0.2', '1.0', '999'),
 i3 + '(set %sself.LG_ShT%s -1.0)))' % (BQ, BQ),
 ind + '(if (and (and (> %s 0.5) (and (> %s 1.5) (< %s 2.5))) (and (< %s 0.0) (and (> (%s %s) 0.5) (< (%s %s) 0.5))))' % (S('SH_On2'), S('LG_State'), S('LG_State'), S('LG_ShT'), K('Abs'), S('LG_S2'), K('Abs'), S('LG_N2')),
 i2 + '(bind (_shh _shok) (%sKismetSystemLibrary.LineTraceSingle%s (+ (+ %s %s) (%s 0.0 0.0 30.0)) (- (+ %s %s) (%s 0.0 0.0 40.0))))' % (BQ, BQ, S('LG_P'), SD, K('MakeVector'), S('LG_P'), SD, K('MakeVector')),
 i2 + '(if (and _shok (and (> (.z %s) 0.7) (< (%s (- (.z %s) (.z %s))) 12.0)))' % (IMP('_shh', 'ImpactNormal'), K('Abs'), IMP('_shh', 'ImpactPoint'), S('LG_P')),
 i3 + '(if (> %s 0.0)' % S('LG_S2'),
 i4 + PLAY % (AI, CL('Ledge_Braced_Right'), '0.15', '0.2', '1.0', '1'),
 i4 + '(else',
 i4 + '  ' + PLAY % (AI, CL('Ledge_Braced_Left'), '0.15', '0.2', '1.0', '1') + '))',
 i3 + '(set %sself.LG_P%s %s)' % (BQ, BQ, IMP('_shh', 'ImpactPoint')),
 i3 + '(set %sself.LG_ShT%s 1.25)))' % (BQ, BQ)]
edits.append({'oldString': x, 'newString': x + NL + NL.join(sh)})
c = '(if (and (and (or (> %s 0.5) (> %s 0.5)) (> %s 0.5)) (> %s %s))' % (S('LG_N2'), S('LG_Jump'), S('LG_Room'), S('LG_T'), S('BR_Gate'))
a = [i for i, x in enumerate(L) if x.strip() == c]; assert len(a) == 1, a
edits.append({'oldString': L[a[0]], 'newString': L[a[0]].replace(c, '(if (and (and (and (or (> %s 0.5) (> %s 0.5)) (> %s 0.5)) (> %s %s)) (< %s 0.0))' % (S('LG_N2'), S('LG_Jump'), S('LG_Room'), S('LG_T'), S('BR_Gate'), S('LG_ShT')))})
m = [i for i, x in enumerate(L) if 'SphL_AS_Ledge_Braced_Mantle' in x and 'PlaySlotAnimationAsDynamicMontage' in x]; assert len(m) == 1
x = L[m[0]]; ind = x[:len(x) - len(x.lstrip())]; i2 = ind + '  '
hc = [ind + '(if (> %s 0.5)' % S('HC_On'),
 i2 + PLAY % (AI, CL('Ledge_FreeHang_Mantle'), '0.15', '0.25', S('HC_Rate'), '1'),
 i2 + '(set %sself.HC_D%s (+ (* %s (* -1.0 %s)) (%s 0.0 0.0 (* -1.0 %s))))' % (BQ, BQ, S('LG_N'), S('HC_Fwd'), K('MakeVector'), S('HC_Down')),
 i2 + '(set %sself.HC_St%s 1.0)' % (BQ, BQ),
 i2 + '(set %sself.LG_EndT%s (/ 1.8 (%s %s 0.1)))' % (BQ, BQ, K('FMax'), S('HC_Rate')),
 i2 + '(else',
 i2 + '  ' + x.strip(),
 i2 + '  (set %sself.HC_St%s 0.0)' % (BQ, BQ),
 i2 + '  (set %sself.LG_EndT%s (/ 2.05 (%s %s 1.0 %s)))))' % (BQ, BQ, K('SelectFloat'), S('BR_Rate'), S('BR_Route'))]
edits.append({'oldString': x, 'newString': NL.join(hc)})
e = [i for i, x in enumerate(L) if x.strip().startswith('(if (and (> %s 2.5) (> %s (/ 2.05' % (S('LG_State'), S('LG_T')))]; assert len(e) == 1, e
x = L[e[0]]; edits.append({'oldString': x, 'newString': x[:len(x) - len(x.lstrip())] + '(if (and (> %s 2.5) (> %s %s))' % (S('LG_State'), S('LG_T'), S('LG_EndT'))})
g = [i for i, x in enumerate(L) if x.strip() == '(' + BQ + 'self.GR_Foot' + BQ + ')']; assert len(g) == 1
x = L[g[0]]; ind = x[:len(x) - len(x.lstrip())]
tk = [ind + '(if (and (and (> %s 0.5) (> %s 2.5)) (< %s %s))' % (S('HC_St'), S('LG_State'), S('LG_T'), S('HC_W')),
      ind + '  (%sself.K2_AddActorWorldOffset%s self (* %s (/ %s (%s %s 0.01))) false true))' % (BQ, BQ, S('HC_D'), S('GR_PDt'), K('FMax'), S('HC_W')),
      ind + '(if (< %s 0.5)' % S('LG_State'), ind + '  (set %sself.HC_St%s 0.0)' % (BQ, BQ), ind + '  (set %sself.LG_ShT%s -1.0))' % (BQ, BQ)]
edits.append({'oldString': x, 'newString': NL.join(tk) + NL + x})
r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rv['revision'], 'scope': '', 'edits': edits})
print('HANG13', 'ok' if not (isinstance(r2, dict) and r2.get('isError')) else str(r2)[:3000], str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:300])

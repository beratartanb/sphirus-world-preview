# m_hanginput13_mcp.py (MCP, in-memory): hang input (2026-11-28, user: "W basınca asıldığı yere tekrar tırmanması gerekmez mi?").
# The hang read the camera-relative move vector (GR_RawIn): after lowering herself off an edge the camera looks at her front, so W meant
# 'away from the wall' = let go. IA_Sph_Move now also stores the raw stick (GR_RawX / GR_RawY); while hanging LG_N2 = GR_RawY (W climb,
# S let go, whatever the camera) and LG_S2 = the screen-sideways input projected on the actor's right (A / D move along the ledge toward
# screen left / right).
import json, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'ClaudeUnreal_20261105')); import umcp; umcp.init()
umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
NL = chr(10); BQ = chr(96); PA = '/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player'; BP = PA + '.BP_HybridA_Player'
have = json.dumps(T('BlueprintToolsets.BlueprintToolset.ListVariables', {'blueprint': {'refPath': BP}}))
for n in ('GR_RawX', 'GR_RawY'):
    if '"%s"' % n not in have: T('BlueprintToolsets.BlueprintToolset.AddVariable', {'blueprint': {'refPath': BP}, 'name': n, 'typeName': 'float'})
T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False})
r = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': ''}); rv = r['content']['returnValue']; L = rv['dsl'].split(NL)
if any('GR_RawY' + BQ in x for x in L): print('HANGINPUT already'); sys.exit()
def S(v): return '(' + BQ + 'self.' + v + BQ + ')'
def K(f): return BQ + 'KismetMathLibrary.' + f + BQ
edits = []
a = [i for i, x in enumerate(L) if x.strip().startswith('(set ' + BQ + 'self.GR_RawIn' + BQ + ' (+ (* (' + BQ + 'KismetMathLibrary.GetForwardVector')]; assert len(a) == 1, a
x = L[a[0]]; ind = x[:len(x) - len(x.lstrip())]
edits.append({'oldString': x, 'newString': x + NL + ind + '(set ' + BQ + 'self.GR_RawX' + BQ + ' _x)' + NL + ind + '(set ' + BQ + 'self.GR_RawY' + BQ + ' _y)'})
z = [i for i, x in enumerate(L) if x.strip().startswith('(set ' + BQ + 'self.GR_RawIn' + BQ + ' (' + BQ + 'KismetMathLibrary.MakeVector' + BQ + ' 0.0))')]; assert len(z) == 2, z
for i in z:
    x = L[i]; ind = x[:len(x) - len(x.lstrip())]; core = '(set ' + BQ + 'self.GR_RawIn' + BQ + ' (' + BQ + 'KismetMathLibrary.MakeVector' + BQ + ' 0.0))'
    body = ind + core; extra = x.strip()[len(core):]
    edits.append({'oldString': L[i - 1] + NL + x, 'newString': L[i - 1] + NL + body + NL + ind + '(set ' + BQ + 'self.GR_RawX' + BQ + ' 0.0)' + NL + ind + '(set ' + BQ + 'self.GR_RawY' + BQ + ' 0.0)' + extra})
a = [i for i, x in enumerate(L) if x.strip().startswith('(set ' + BQ + 'self.LG_N2' + BQ + ' ')]; assert len(a) == 1
x = L[a[0]]; ind = x[:len(x) - len(x.lstrip())]
edits.append({'oldString': x, 'newString': ind + '(set ' + BQ + 'self.LG_N2' + BQ + ' ' + S('GR_RawY') + ')'})
a = [i for i, x in enumerate(L) if x.strip().startswith('(set ' + BQ + 'self.LG_S2' + BQ + ' ')]; assert len(a) == 1
x = L[a[0]]; ind = x[:len(x) - len(x.lstrip())]
CR = '(%s (%s 0.0 0.0 (.yaw (%sself.GetControlRotation%s))))' % (K('GetRightVector'), K('MakeRotator'), BQ, BQ)
edits.append({'oldString': x, 'newString': ind + '(set %sself.LG_S2%s (* %s (%s %s (%sself.GetActorRightVector%s self))))' % (BQ, BQ, S('GR_RawX'), K('Dot_VectorVector'), CR, BQ, BQ)})
r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rv['revision'], 'scope': '', 'edits': edits})
print('HANGINPUT', 'ok' if not (isinstance(r2, dict) and r2.get('isError')) else str(r2)[:2500], str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:200])

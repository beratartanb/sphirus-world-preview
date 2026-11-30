# m_r19c_mcp.py (MCP, in-memory, ONE read + ONE edit right after a relaunch): swim mesh height from the real water surface. The house
# pond is 105-145 cm deep (bed -205..-245, water -100, q_pond19.py), so the floating capsule often rests on the bed above its buoyancy
# equilibrium and a fixed mesh drop (SW_Drop) would lift the swimming body out of the water. Each swimming tick the surface is the top of
# the current physics volume (MovementComponent.GetPhysicsVolume bounds); the mesh root goes to surface - SW_RootS (swim loop: root =
# surface) or surface - SW_RootI (treading idle, head 143 above the root).
import json, sys, os
OFF = '--offline' in sys.argv
if not OFF:
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'ClaudeUnreal_20261105')); import umcp; umcp.init()
    umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
NL = chr(10); BQ = chr(96); PA = '/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player'; BP = PA + '.BP_HybridA_Player'
if not OFF:
    have = json.dumps(T('BlueprintToolsets.BlueprintToolset.ListVariables', {'blueprint': {'refPath': BP}}))
    for n in ('SW_Surf', 'SW_RootS', 'SW_RootI'):
        if '"%s"' % n not in have:
            T('BlueprintToolsets.BlueprintToolset.AddVariable', {'blueprint': {'refPath': BP}, 'name': n, 'typeName': 'float'})
            T('BlueprintToolsets.BlueprintToolset.SetVariableInstanceEditable', {'blueprint': {'refPath': BP}, 'variableName': n, 'bInstanceEditable': True})
    T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False})
def K(f): return BQ + 'KismetMathLibrary.' + f + BQ
def S(v): return '(' + BQ + 'self.' + v + BQ + ')'
CM = S('CharacterMovement'); LOC = '(%sself.K2_GetActorLocation%s)' % (BQ, BQ)
SWIM = '(%sNavMovementComponent.IsSwimming%s %s)' % (BQ, BQ, CM)
rv = {'dsl': open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'm_r19_dry.txt'), encoding='utf8').read(), 'revision': ''} if OFF else T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': ''})['content']['returnValue']
d = rv['dsl']; L = d.split(NL)
if 'self.SW_Surf' + BQ in d: print('R19C already'); sys.exit()
zp = [x for x in L if x.strip() == '(set %sself.SW_ZPrev%s %s)' % (BQ, BQ, S('SW_ZCur'))]; assert len(zp) == 1, len(zp); zp = zp[0]
ind = zp[:len(zp) - len(zp.lstrip())]
zc = [x for x in L if x.strip().startswith('(set %sself.SW_ZCur%s' % (BQ, BQ))]; assert len(zc) == 1, len(zc); zc = zc[0]
oldt = '(%s (%s %s %s (> %s 0.5)) 0.0 (and (> %s 0.5) %s))' % (K('SelectFloat'), K('SelectFloat'), S('SW_Drop'), S('SW_DropI'), S('SW_Clip'), S('SW_On'), SWIM)
assert zc.count(oldt) == 1, 'target'
newt = '(%s (+ (- (- (.z %s) 88.0) %s) (%s %s %s (> %s 0.5))) 0.0 (and (> %s 0.5) %s))' % (K('SelectFloat'), LOC, S('SW_Surf'), K('SelectFloat'), S('SW_RootS'), S('SW_RootI'), S('SW_Clip'), S('SW_On'), SWIM)
surf = [ind + '(if (and (> %s 0.5) %s)' % (S('SW_On'), SWIM),
        ind + '  (bind (_sworigin _swextent) (%sActor.GetActorBounds%s (%sMovementComponent.GetPhysicsVolume%s %s) false false))' % (BQ, BQ, BQ, BQ, CM),
        ind + '  (set %sself.SW_Surf%s (+ (.z _sworigin) (.z _swextent))))' % (BQ, BQ)]
edits = [{'oldString': zp, 'newString': NL.join(surf) + NL + zp}, {'oldString': zc, 'newString': zc.replace(oldt, newt)}]
for e in edits: assert d.count(e['oldString']) == 1
if OFF: [print('DRY', e['newString'][:400]) for e in edits]; sys.exit()
r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rv['revision'], 'scope': '', 'edits': edits})
print('EDIT', len(edits), 'ok' if not (isinstance(r2, dict) and r2.get('isError')) else str(r2)[:2000])
print('R19C', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:400])

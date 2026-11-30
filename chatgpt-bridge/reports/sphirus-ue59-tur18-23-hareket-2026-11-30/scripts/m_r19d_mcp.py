# m_r19d_mcp.py (MCP, in-memory, ONE read + ONE edit right after a relaunch): swim mesh height closed-loop on the DRIVER PELVIS. In the
# house pond (capsule resting on the 1.05-1.45 m bed) the driver pelvis sat 47 cm above the root, in the deep test pool 23 cm (leg IK /
# pose pitch differ), so a root-based target left the head 40-50 cm out of the water (r19_pond1). Now while swimming SW_ZCur integrates
# (driver pelvis z - (surface - depth)) x SW_ZK x dt: depth SW_RootS (swim loop) / SW_RootI (treading); out of the water it eases to 0.
import json, sys, os
OFF = '--offline' in sys.argv
if not OFF:
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'ClaudeUnreal_20261105')); import umcp; umcp.init()
    umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
NL = chr(10); BQ = chr(96); PA = '/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player'; BP = PA + '.BP_HybridA_Player'
def K(f): return BQ + 'KismetMathLibrary.' + f + BQ
def S(v): return '(' + BQ + 'self.' + v + BQ + ')'
CM = S('CharacterMovement'); SWIM = '(%sNavMovementComponent.IsSwimming%s %s)' % (BQ, BQ, CM)
DT = '(%s %s 0.004 0.05)' % (K('FClamp'), S('GR_PDt'))
if OFF:
    d = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'm_r19_dry.txt'), encoding='utf8').read()
    old = '(%s (%s %s %s (> %s 0.5)) 0.0 (and (> %s 0.5) %s))' % (K('SelectFloat'), K('SelectFloat'), S('SW_Drop'), S('SW_DropI'), S('SW_Clip'), S('SW_On'), SWIM)
    d = d.replace(old, '(%s (+ (- (- (.z (%sself.K2_GetActorLocation%s)) 88.0) %s) (%s %s %s (> %s 0.5))) 0.0 (and (> %s 0.5) %s))' % (K('SelectFloat'), BQ, BQ, S('SW_Surf'), K('SelectFloat'), S('SW_RootS'), S('SW_RootI'), S('SW_Clip'), S('SW_On'), SWIM))
    rv = {'dsl': d, 'revision': ''}
else:
    rv = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': ''})['content']['returnValue']
d = rv['dsl']; L = d.split(NL)
if '"pelvis") ) (- ' in d and 'SW_Surf' in d and 'm_r19d' in d: print('R19D already'); sys.exit()
zc = [x for x in L if x.strip().startswith('(set %sself.SW_ZCur%s' % (BQ, BQ))]; assert len(zc) == 1, len(zc); zc = zc[0]
assert 'SW_Surf' in zc, 'needs m_r19c'
ind = zc[:len(zc) - len(zc.lstrip())]
PEL = '(.z (%sSceneComponent.GetSocketLocation%s %s "pelvis"))' % (BQ, BQ, S('Mesh'))
DEP = '(%s %s %s (> %s 0.5))' % (K('SelectFloat'), S('SW_RootS'), S('SW_RootI'), S('SW_Clip'))
new = ind + '(set %sself.SW_ZCur%s (%s (+ %s (%s (* (- %s (- %s %s)) (* %s %s)) -8.0 8.0)) (%s %s 0.0 %s %s) (and (> %s 0.5) %s)))' % (
    BQ, BQ, K('SelectFloat'), S('SW_ZCur'), K('FClamp'), PEL, S('SW_Surf'), DEP, S('SW_ZK'), DT, K('FInterpTo'), S('SW_ZCur'), DT, S('SW_ZK'), S('SW_On'), SWIM)
edits = [{'oldString': zc, 'newString': new}]
for e in edits: assert d.count(e['oldString']) == 1
if OFF: print('DRY', new.strip()[:500]); sys.exit()
r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rv['revision'], 'scope': '', 'edits': edits})
print('EDIT', len(edits), 'ok' if not (isinstance(r2, dict) and r2.get('isError')) else str(r2)[:2000])
print('R19D', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:400])

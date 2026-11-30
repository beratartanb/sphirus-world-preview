# m_cam25_mcp.py (MCP, in-memory; --vars first): state camera - climb / hang framing in the single camera owner AC_Sph_Camera.
# Every traversal route (ledge catch, hang, shimmy, push-up, mantle) runs in MOVE_Flying; ClimbA eases in/out (rate CL_K) and adds
# CL_D to the arm length and CL_Z to the socket height so hands, edge, body and the top stay in frame. ReduceMotion halves the change.
import json, sys, os
VARS = '--vars' in sys.argv; HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'ClaudeUnreal_20261105')); import umcp; umcp.init(); umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
NL = chr(10); BQ = chr(96); PA = '/Game/Sphirus/Player/Camera/AC_Sph_Camera'; BP = PA + '.AC_Sph_Camera'
if VARS:
    have = json.dumps(T('BlueprintToolsets.BlueprintToolset.ListVariables', {'blueprint': {'refPath': BP}}))
    for n in ('ClimbA', 'CL_D', 'CL_Z', 'CL_K'):
        if '"%s"' % n not in have:
            T('BlueprintToolsets.BlueprintToolset.AddVariable', {'blueprint': {'refPath': BP}, 'name': n, 'typeName': 'float'})
            T('BlueprintToolsets.BlueprintToolset.SetVariableInstanceEditable', {'blueprint': {'refPath': BP}, 'variableName': n, 'bInstanceEditable': True})
    print('VARS', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:120]); sys.exit()
K = lambda f: BQ + 'KismetMathLibrary.' + f + BQ; S = lambda v: '(%sself.%s%s)' % (BQ, v, BQ)
rv = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': ''})['content']['returnValue']; d = rv['dsl']; L = d.split(NL)
if 'self.ClimbA' + BQ in d: print('CAM25 already'); sys.exit()
so = [x for x in L if x.strip().startswith('(set %sSpringArmComponent.SocketOffset%s ' % (BQ, BQ))]; ta = [x for x in L if x.strip().startswith('(set %sSpringArmComponent.TargetArmLength%s ' % (BQ, BQ))]
assert len(so) == 1 and len(ta) == 1
o1, o2 = so[0], ta[0]; ib = o1[:len(o1) - len(o1.lstrip())]
oldz = '(+ %s %s)' % (S('Z'), S('SB_Z')); assert o1.count(oldz) == 1
RM = '(%s 0.5 1.0 %s)' % (K('SelectFloat'), S('ReduceMotion'))
cl = ib + '(set %sself.ClimbA%s (%s %s (%s 1.0 0.0 (%sNavMovementComponent.IsFlying%s (%sPawn.GetMovementComponent%s (%sActorComponent.GetOwner%s self)))) (%s DeltaSeconds 0.0 0.1) %s))' % (BQ, BQ, K('FInterpTo'), S('ClimbA'), K('SelectFloat'), BQ, BQ, BQ, BQ, BQ, BQ, K('FClamp'), S('CL_K'))
n1 = cl + NL + o1.replace(oldz, '(+ %s (* (* %s %s) %s))' % (oldz, S('ClimbA'), S('CL_Z'), RM))
oldl = '(set %sSpringArmComponent.TargetArmLength%s %s (%sself.Arm%s))' % (BQ, BQ, S('L'), BQ, BQ); assert o2.strip() == oldl, o2.strip()[:120]
n2 = o2.replace(S('L') + ' (', '(+ %s (* (* %s %s) %s)) (' % (S('L'), S('ClimbA'), S('CL_D'), RM), 1)
for o, n in ((o1, n1), (o2, n2)): assert d.count(o) == 1
r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rv['revision'], 'scope': '', 'edits': [{'oldString': o1, 'newString': n1}, {'oldString': o2, 'newString': n2}]})
print('EDIT', 'ok' if not (isinstance(r2, dict) and r2.get('isError')) else str(r2)[:1500])
print('CAM25', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:300])

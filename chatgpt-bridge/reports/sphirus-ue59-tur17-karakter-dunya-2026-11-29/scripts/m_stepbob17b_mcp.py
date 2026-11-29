# m_stepbob17b_mcp.py (MCP, in-memory): the step-bob ground gate via Pawn.GetMovementComponent -> IsMovingOnGround evaluated false in
# AC_Sph_Camera (SB_Z stayed 0 while the pelvis bobbed +-2.5 cm); replace it with |vertical velocity| < 150 cm/s (jumps / falls exceed it).
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'ClaudeUnreal_20261105')); import umcp; umcp.init()
umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
BQ = chr(96); PA = '/Game/Sphirus/Player/Camera/AC_Sph_Camera'; BP = PA + '.AC_Sph_Camera'
rv = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': ''})['content']['returnValue']
old = '(%sNavMovementComponent.IsMovingOnGround%s (%sPawn.GetMovementComponent%s _ascharacter))' % (BQ, BQ, BQ, BQ)
new = '(< (%sKismetMathLibrary.Abs%s (.z (%sActor.GetVelocity%s _ascharacter))) 150.0)' % (BQ, BQ, BQ, BQ)
print('COUNT', rv['dsl'].count(old))
if rv['dsl'].count(old) == 1:
    r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rv['revision'], 'scope': '', 'edits': [{'oldString': old, 'newString': new}]})
    print('EDIT', 'ok' if not (isinstance(r2, dict) and r2.get('isError')) else str(r2)[:1200])
print(str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:200])
print('VERIFY', T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': ''})['content']['returnValue']['dsl'].count(new))

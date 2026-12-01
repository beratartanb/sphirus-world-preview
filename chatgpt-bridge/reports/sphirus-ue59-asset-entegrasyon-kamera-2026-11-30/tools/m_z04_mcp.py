# m_z04_mcp.py: BP_Sph_TravZone partner support (paired demo moves): Partner (SkeletalMeshActor in the lab) plays PartnerAnim when the zone
# starts. --vars then --write (edits the trigger branch only: one statement before the first ZNext call).
import sys
sys.path.insert(0, r'C:\Users\berat\Documents\Unreal Projects\sphirus_UE59\Tools\ClaudeUnreal_20261105'); import umcp; umcp.init(); umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
BQ = chr(96); PA = '/Game/Sphirus/Player/Traversal/Zones/BP_Sph_TravZone'; BP = PA + '.BP_Sph_TravZone'; B = {'blueprint': {'refPath': BP}}
if '--vars' in sys.argv:
    print(str(T('BlueprintToolsets.BlueprintToolset.AddObjectVariable', dict(B, name='Partner', objectClass={'refPath': '/Script/Engine.SkeletalMeshActor'}, options={'category': 'Zone'})))[:100])
    print(str(T('BlueprintToolsets.BlueprintToolset.AddObjectVariable', dict(B, name='PartnerAnim', objectClass={'refPath': '/Script/Engine.AnimationAsset'}, options={'category': 'Zone'})))[:100])
    for v in ('Partner', 'PartnerAnim'): T('BlueprintToolsets.BlueprintToolset.SetVariableInstanceEditable', dict(B, variableName=v, bInstanceEditable=True))
    print('COMPILE', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:120])
if '--write' in sys.argv:
    r = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': ''}); rv = r['content']['returnValue']; d = rv['dsl']
    L = [x for x in d.split(chr(10)) if 'MOVE_Flying' in x]; assert len(L) == 1, L
    o = L[0]; ind = o[:len(o) - len(o.lstrip())]
    add = ind + '(if (!= (%sself.Partner%s) null) (%sSkeletalMeshComponent.PlayAnimation%s (%sSkeletalMeshActor.SkeletalMeshComponent%s (%sself.Partner%s)) (%sself.PartnerAnim%s) false))' % ((BQ, BQ) * 5)
    if 'self.Partner' in d: print('Z04 already'); sys.exit()
    r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rv['revision'], 'scope': '', 'edits': [{'oldString': o, 'newString': o + chr(10) + add}]})
    print('EDIT', 'ok' if not r2.get('isError') else str(r2)[:1200])
    print('COMPILE', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:120])

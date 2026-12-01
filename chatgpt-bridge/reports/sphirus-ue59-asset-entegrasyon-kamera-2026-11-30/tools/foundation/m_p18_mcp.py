# m_p18_mcp.py (2026-12-01): zone ENTRY frame - the locomotion world foot IK is off for the whole zone, from the frame the zone starts.
# Measured (n6_Paired_PullUp, pop metric of a_ct.py): the zone aligns the capsule at entry (51 cm in one frame); the pawn's locomotion foot IK
# (ABP FootTL / FootTR, world targets one frame old, weight FootAL / FootAR = stance / lock / slope terms, 1.0 when standing still) left the visible
# foot 20 cm behind for that frame. TZ_W cannot gate it (it is an interpolated weight and the posture layers need its ramp).
# Pawn: new float TZ_Hard; FootAL / FootAR x (1 - TZ_Hard). Zone: sets pawn TZ_Hard 1 where it starts (next to TZ_FootWall), 0 where it finishes.
# Steps: --vars (pawn variable), --pawn (GR_Foot), --zone. Compile after each.
import sys
sys.path.insert(0, r'C:\Users\berat\Documents\Unreal Projects\sphirus_UE59\Tools\ClaudeUnreal_20261105'); import umcp; umcp.init(); umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
PA = '/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player'; BP = PA + '.BP_HybridA_Player'; BQ = chr(96); NL = chr(10)
ZA = '/Game/Sphirus/Player/Traversal/Zones/BP_Sph_TravZone'; ZB = ZA + '.BP_Sph_TravZone'; ABP = '/Game/Sphirus/Player/GASP/ABP_Sph_Body_GASP'
def q(s): return s.replace("'", BQ)
def ok(r): return 'ok' if not (isinstance(r, dict) and r.get('isError')) else str(r)[:1500]
if '--vars' in sys.argv:
    print(str(T('BlueprintToolsets.BlueprintToolset.AddVariable', {'blueprint': {'refPath': BP}, 'name': 'TZ_Hard', 'typeName': 'float'}))[:80])
    print('COMPILE', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:120])
if '--pawn' in sys.argv:
    S = 'EventGraph/GR_Foot'; r = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': S}); d = r['content']['returnValue']['dsl']; rev = r['content']['returnValue']['revision']; E = []
    assert 'TZ_Hard' not in d, 'already'
    for s in ('L', 'R'):
        k = q("(set '%s.FootA%s' ('KismetMathLibrary.FMax' 0.0 " % (ABP, s)); l = [x for x in d.split(NL) if k in x]; assert len(l) == 1, (s, len(l)); o = l[0]
        tail = q(" _asabp_sph_body_gasp)"); assert o.rstrip().endswith(tail.strip()), o[-80:]
        expr = o[o.index(k) + len(q("(set '%s.FootA%s' " % (ABP, s))):o.rindex(tail)]
        E.append((o, o[:o.index(k)] + q("(set '%s.FootA%s' (* (- 1.0 ('self.TZ_Hard')) " % (ABP, s)) + expr + ')' + tail))
    r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rev, 'scope': S, 'edits': [{'oldString': a, 'newString': b} for a, b in E]})
    print('P18 PAWN', ok(r2)); print('COMPILE', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:120])
if '--zone' in sys.argv:
    r = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': ZA, 'scope': ''}); d = r['content']['returnValue']['dsl']; rev = r['content']['returnValue']['revision']; E = []
    assert 'TZ_Hard' not in d, 'already'
    for x in d.split(NL):
        if q("BP_HybridA_Player.TZ_FootWall' ('self.FootWall')") in x: E.append((x, x + NL + x.replace(q("TZ_FootWall' ('self.FootWall')"), q("TZ_Hard' 1.0"))))
        elif q("BP_HybridA_Player.TZ_FootWall' 0.0") in x: E.append((x, x + NL + x.replace(q("TZ_FootWall' 0.0"), q("TZ_Hard' 0.0"))))
    assert len(E) >= 2, len(E)
    r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': ZA, 'revision': rev, 'scope': '', 'edits': [{'oldString': a, 'newString': b} for a, b in E]})
    print('P18 ZONE', len(E), ok(r2)); print('COMPILE', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': ZB}, 'bWarningsAsErrors': False}))[:120])

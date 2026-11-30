# m_r23f_mcp.py (MCP, in-memory; --vars first): round 23 run jitter. Variable-frame-time run (d2023rv_runlong2, 22-60 fps): visible feet
# 1.6-2.0x the driver-foot acceleration (fixed step 1.1x); head / pelvis / hands = driver. The visible foot IK targets FootTL/TR are the
# driver's world foot sockets read in the actor tick (before this frame's CMC move); a frame-timing mismatch between that world target and
# the visible pose is velocity x dt - constant at a fixed step, jitter when dt varies. Compensation term: target + Velocity x dt x FT_VK
# (FT_VK 0 = unchanged; sign / size chosen by measurement).
import json, sys, os
VARS = '--vars' in sys.argv; HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'ClaudeUnreal_20261105')); import umcp; umcp.init(); umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
NL = chr(10); BQ = chr(96); PA = '/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player'; BP = PA + '.BP_HybridA_Player'
if VARS:
    have = json.dumps(T('BlueprintToolsets.BlueprintToolset.ListVariables', {'blueprint': {'refPath': BP}}))
    if '"FT_VK"' not in have:
        T('BlueprintToolsets.BlueprintToolset.AddVariable', {'blueprint': {'refPath': BP}, 'name': 'FT_VK', 'typeName': 'float'})
        T('BlueprintToolsets.BlueprintToolset.SetVariableInstanceEditable', {'blueprint': {'refPath': BP}, 'variableName': 'FT_VK', 'bInstanceEditable': True})
    print('VARS', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:120]); sys.exit()
VEL = '(%sself.GetVelocity%s)' % (BQ, BQ); DT = '(%sKismetMathLibrary.FClamp%s (%sself.GR_PDt%s) 0.004 0.05)' % (BQ, BQ, BQ, BQ)
for s in ('R', 'L'):
    rv = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': ''})['content']['returnValue']; d = rv['dsl']
    if 'self.FT_VK' + BQ in d and s == 'R': print('R23F already'); sys.exit()
    pre = '(set %s/Game/Sphirus/Player/GASP/ABP_Sph_Body_GASP.FootT%s%s ' % (BQ, s, BQ); suf = ' _asabp_sph_body_gasp)'
    m = [x for x in d.split(NL) if x.strip().startswith(pre)]; assert len(m) == 1 and m[0].rstrip().endswith(suf), (s, len(m))
    o = m[0].rstrip(); ib = o[:len(o) - len(o.lstrip())]; X = o.strip()[len(pre):-len(suf)]
    n = ib + pre + '(+ %s (* %s (* %s (%sself.FT_VK%s))))' % (X, VEL, DT, BQ, BQ) + suf
    assert d.count(o) == 1
    r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rv['revision'], 'scope': '', 'edits': [{'oldString': o, 'newString': n}]})
    print('EDIT', s, 'ok' if not (isinstance(r2, dict) and r2.get('isError')) else str(r2)[:1500])
print('R23F', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:300])

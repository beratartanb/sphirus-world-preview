# m_g01_mcp.py (MCP, in-memory; run --vars first, then without): 2026-12-01 user "boynu garip, duruş eğik, eller yanlış - aldığımız
# animasyondan al". Measured (PIE L_Sph_MoveTest, walk 112 cm/s): the posture servo (VI_* -> ABP_Sph_Body_GASP PSpine/PNeck/PHead/PArm/
# PFore) adds +15 deg spine_03, -13 neck_01, +10 head, -15 arms on the Girl walk -> visible trunk 11.9 deg vs clip 1.0, arm lateral swing
# 18 vs 7 deg. With VI_* = 0 the visible body follows the clip (trunk 3.9, residual = skeleton geometry). Locomotion weight PS_LocoK:
# 1 below PS_LocoV0 cm/s (idle posture kept), 0 above PS_LocoV1 (clip posture/neck/arms/hands), 1 while crouching; smoothed by PS_LocoRate.
# Multiplies the 10 VI_* writes and HandOpenW / HandGripW (EnviroSense finger overlays) - the clip's own hands while moving.
import json, sys, os
VARS = '--vars' in sys.argv; HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'ClaudeUnreal_20261105')); import umcp; umcp.init(); umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
NL = chr(10); BQ = chr(96); PA = '/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player'; BP = PA + '.BP_HybridA_Player'
NEW = ('PS_LocoK', 'PS_LocoV0', 'PS_LocoV1', 'PS_LocoRate')
if VARS:
    have = json.dumps(T('BlueprintToolsets.BlueprintToolset.ListVariables', {'blueprint': {'refPath': BP}}))
    for v in NEW:
        if '"%s"' % v not in have:
            T('BlueprintToolsets.BlueprintToolset.AddVariable', {'blueprint': {'refPath': BP}, 'name': v, 'typeName': 'float'})
            T('BlueprintToolsets.BlueprintToolset.SetVariableInstanceEditable', {'blueprint': {'refPath': BP}, 'variableName': v, 'bInstanceEditable': True})
    print('VARS', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:160]); sys.exit()
K = lambda f: BQ + 'KismetMathLibrary.' + f + BQ; S = lambda v: '(%sself.%s%s)' % (BQ, v, BQ)
rv = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': ''})['content']['returnValue']; d = rv['dsl']; L = d.split(NL)
if 'self.PS_LocoK' + BQ in d: print('G01 already'); sys.exit()
ABP = BQ + '/Game/Sphirus/Player/GASP/ABP_Sph_Body_GASP.'
TAIL = ' _asabp_sph_body_gasp)'
edits = []
for var in ('VI_Spine3', 'VI_Spine5', 'VI_Neck1', 'VI_Head', 'VI_ClavL', 'VI_ClavR', 'VI_ArmL', 'VI_ArmR', 'VI_ForeL', 'VI_ForeR', 'HandOpenW', 'HandGripW'):
    pre = '(set ' + ABP + var + BQ + ' '
    m = [x for x in L if x.strip().startswith(pre)]; assert len(m) == 1, (var, len(m)); o = m[0]
    s0 = o.index(pre) + len(pre); e0 = o.rindex(TAIL)
    expr = o[s0:e0]
    n = o[:s0] + '(* %s %s)' % (expr, S('PS_LocoK')) + o[e0:]
    assert d.count(o) == 1, var; edits.append({'oldString': o, 'newString': n})
anchor = [x for x in L if x.strip() == '(if %s' % S('PS_On')]
assert len(anchor) == 1, len(anchor); a = anchor[0]; ind = a[:len(a) - len(a.lstrip())]
upd = ind + '(set %sself.PS_LocoK%s (%s %s (%s 1.0 (%s (%s (%sself.GetVelocity%s)) %s %s 1.0 0.0) (or (%sNavMovementComponent.IsCrouching%s (%sself.CharacterMovement%s)) (> %s 0.5))) %s %s))' % (
    BQ, BQ, K('FInterpTo'), S('PS_LocoK'), K('SelectFloat'), K('MapRangeClamped'), K('VSizeXY'), BQ, BQ, S('PS_LocoV0'), S('PS_LocoV1'),
    BQ, BQ, BQ, BQ, S('SW_On'), S('GR_PDt'), S('PS_LocoRate'))
edits.append({'oldString': a, 'newString': upd + NL + a})
if '--offline' in sys.argv:
    for e in edits: print('OLD', e['oldString'][:160]); print('NEW', e['newString'][:260])
    sys.exit()
r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rv['revision'], 'scope': '', 'edits': edits})
print('EDIT', 'ok' if not (isinstance(r2, dict) and r2.get('isError')) else str(r2)[:1500])
print('G01', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:300])

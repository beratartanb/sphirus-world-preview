# m_r19e_mcp.py (MCP, in-memory, ONE read + ONE edit right after a relaunch): user 2026-11-29 (screenshot of the hip-height palm press +
# own photo): "El bu pozisyonda bileği ters dönmüş bu gerçekçi değil. İkinci fotoğraftaki gibi". The touch palm rotation (PalmL/R) used the
# actor FORWARD direction (tangent to the wall) as the finger axis, so a hand hanging at hip height was turned fingers-forward = wrist
# bent back ~90 deg. The finger axis is now the shoulder -> wrist-target line projected onto the wall plane: the hand continues the
# forearm (neutral wrist) - fingers down for a low touch, up/forward for a high one. Contact reach / hand mode values stay in defaults.
# + user: "Yüzmede el biçimini yüzmeye uygun yap şuan parmaklar yamuk duruyor": the hand-pose overlays (HandOpenW flat / HandGripW grip)
# were zeroed under any montage, so the swim loop showed the raw retargeted fingers. While swimming: flat hand SW_HandO + slight cup SW_HandG.
import json, sys, os
OFF = '--offline' in sys.argv
if not OFF:
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'ClaudeUnreal_20261105')); import umcp; umcp.init()
    umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
NL = chr(10); BQ = chr(96); PA = '/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player'; BP = PA + '.BP_HybridA_Player'
def S(v): return '(' + BQ + 'self.' + v + BQ + ')'
rv = {'dsl': open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'Saved', 'UE59Work', 'r19', 'pawn_dsl.txt'), encoding='utf8').read(), 'revision': ''} if OFF else T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': ''})['content']['returnValue']
d = rv['dsl']; L = d.split(NL)
FWD = '(%sself.GetActorForwardVector%s)' % (BQ, BQ)
edits = []
for s, up in (('L', 'upperarm_l'), ('R', 'upperarm_r')):
    pre = '(set %s/Game/Sphirus/Player/GASP/ABP_Sph_Body_GASP.Palm%s%s (' % (BQ, s, BQ)
    m = [x for x in L if x.strip().startswith(pre)]; assert len(m) == 1, (s, len(m)); line = m[0]
    if 'EN_T' + s in line: print('R19E already', s); continue
    assert line.count(FWD) == 4 and line.count('CT_ReachF') == 4, line.count(FWD)
    ARM = '(- %s (%sSceneComponent.GetSocketLocation%s (%sself.Manny%s) "%s"))' % (S('EN_T' + s), BQ, BQ, BQ, BQ, up)
    edits.append({'oldString': line, 'newString': line.replace(FWD, ARM)})
CM = S('CharacterMovement'); SWIM = '(%sNavMovementComponent.IsSwimming%s %s)' % (BQ, BQ, CM)
for w, v in (('HandOpenW', 'SW_HandO'), ('HandGripW', 'SW_HandG')):
    pre = '(set %s/Game/Sphirus/Player/GASP/ABP_Sph_Body_GASP.%s%s (' % (BQ, w, BQ)
    m = [x for x in L if x.strip().startswith(pre)]; assert len(m) == 1, (w, len(m)); line = m[0]
    if v in line: continue
    tail = ' _asabp_sph_body_gasp)'; assert line.endswith(tail)
    body = line[len(line) - len(line.lstrip()) + len(pre) - 1:len(line) - len(tail)]
    ind = line[:len(line) - len(line.lstrip())]
    edits.append({'oldString': line, 'newString': ind + pre[:-1] + '(%sKismetMathLibrary.SelectFloat%s (* %s (%sKismetMathLibrary.SelectFloat%s 1.0 0.0 (> %s 0.5))) %s %s)' % (BQ, BQ, S(v), BQ, BQ, S('SW_On'), body, SWIM) + tail})
if not OFF:
    have = json.dumps(T('BlueprintToolsets.BlueprintToolset.ListVariables', {'blueprint': {'refPath': BP}}))
    for n in ('SW_HandO', 'SW_HandG'):
        if '"%s"' % n not in have:
            T('BlueprintToolsets.BlueprintToolset.AddVariable', {'blueprint': {'refPath': BP}, 'name': n, 'typeName': 'float'})
            T('BlueprintToolsets.BlueprintToolset.SetVariableInstanceEditable', {'blueprint': {'refPath': BP}, 'variableName': n, 'bInstanceEditable': True})
            raise SystemExit('vars added - rerun for the edit')
for e in edits: assert d.count(e['oldString']) == 1
if not edits: sys.exit()
if OFF: [print('DRY', e['newString'].strip()[:420]) for e in edits]; sys.exit()
r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rv['revision'], 'scope': '', 'edits': edits})
print('EDIT', len(edits), 'ok' if not (isinstance(r2, dict) and r2.get('isError')) else str(r2)[:2000])
print('R19E', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:400])

# m_r24d_mcp.py (MCP, in-memory; --vars first): crouch hands v2 (hk_cr24 on d2024cq_crouch).
#  1 crouch walk: the target came within 3.5 cm of the visible thigh although pushed with radius CR_R - the crouched thigh is nearly
#    horizontal, the offset from it is vertical, and the m_r24b push was horizontal (Normal2D) -> 3D normal now.
#  2 stand-up: the target stays clear (24 cm) but the crouch hand-IK weight (CR_A, rate CR_K 6) fades in ~0.3 s while the stand-up clip
#    itself sweeps the hands through the thigh (3.7 cm). Fade-out gets its own slower rate CR_KOut.
import json, sys, os
VARS = '--vars' in sys.argv; HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'ClaudeUnreal_20261105')); import umcp; umcp.init(); umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
NL = chr(10); BQ = chr(96); PA = '/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player'; BP = PA + '.BP_HybridA_Player'
if VARS:
    have = json.dumps(T('BlueprintToolsets.BlueprintToolset.ListVariables', {'blueprint': {'refPath': BP}}))
    if '"CR_KOut"' not in have:
        T('BlueprintToolsets.BlueprintToolset.AddVariable', {'blueprint': {'refPath': BP}, 'name': 'CR_KOut', 'typeName': 'float'})
        T('BlueprintToolsets.BlueprintToolset.SetVariableInstanceEditable', {'blueprint': {'refPath': BP}, 'variableName': 'CR_KOut', 'bInstanceEditable': True})
    print('VARS', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:120]); sys.exit()
K = lambda f: BQ + 'KismetMathLibrary.' + f + BQ; S = lambda v: '(%sself.%s%s)' % (BQ, v, BQ)
rv = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': ''})['content']['returnValue']; d = rv['dsl']; L = d.split(NL)
if 'self.CR_KOut' + BQ in d: print('R24D already'); sys.exit()
edits = []
for s in ('L', 'R'):
    pre = '(set %s/Game/Sphirus/Player/GASP/ABP_Sph_Body_GASP.LedgeT%s%s ' % (BQ, s, BQ)
    m = [x for x in L if x.strip().startswith(pre)]; assert len(m) == 1; o = m[0]
    a = '(%s 0.0 (- %s ' % (K('FMax'), S('CR_R')); i = o.index(a); j = o.rindex('(' + K('Vector_Normal2D') + ' ', 0, i)
    assert o.count('(' + K('Vector_Normal2D') + ' ') >= 1
    n = o[:j] + '(' + K('Normal') + ' ' + o[j + len('(' + K('Vector_Normal2D') + ' '):]
    assert d.count(o) == 1; edits.append({'oldString': o, 'newString': n})
cr = [x for x in L if x.strip().startswith('(set %sself.CR_A%s ' % (BQ, BQ))]; assert len(cr) == 1; o = cr[0]
old = '%s))' % S('CR_K'); assert o.rstrip().endswith(old), o[-80:]
n = o.rstrip()[:-len(old)] + '(%s %s %s %s)))' % (K('SelectFloat'), S('CR_K'), S('CR_KOut'), S('bIsCrouched'))
edits.append({'oldString': o, 'newString': n})
r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rv['revision'], 'scope': '', 'edits': edits})
print('EDIT', 'ok' if not (isinstance(r2, dict) and r2.get('isError')) else str(r2)[:1500])
print('R24D', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:300])

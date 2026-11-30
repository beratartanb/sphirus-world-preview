# m_r22b_mcp.py (MCP, in-memory; --vars first, then the edit): round 22 follow-up after d20n_*.
#  1 crouch hand IK pulled BOTH hands back by CR_Back (left 29 -> 11 cm ahead of the pelvis, but right 9 -> -10 = into the hip): the pull is
#    now only the part of the driver hand's forward offset beyond CR_Keep, capped at CR_Back.
#  2 crouch stop took 1.48 s / 134 cm from 165 cm/s: the clip-bound brake follows the long crouch stop clip down to ClipMin (100 cm/s2).
#    While crouched the pawn raises AC_Sph_Motion.ClipMin to CR_ClipMin, standing it restores CR_ClipMin0.
#  3 stairs stumble never fired: the stair speed cap slows jog and sprint to the same ~330 cm/s at the first step, so the condition is
#    the sprint request (GR_GaitSel >= 2) instead of a speed above the jog.
import json, sys, os
VARS = '--vars' in sys.argv; HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'ClaudeUnreal_20261105')); import umcp; umcp.init(); umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
NL = chr(10); BQ = chr(96); PA = '/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player'; BP = PA + '.BP_HybridA_Player'
if VARS:
    have = json.dumps(T('BlueprintToolsets.BlueprintToolset.ListVariables', {'blueprint': {'refPath': BP}}))
    for n in ('CR_Keep', 'CR_ClipMin', 'CR_ClipMin0'):
        if '"%s"' % n not in have:
            T('BlueprintToolsets.BlueprintToolset.AddVariable', {'blueprint': {'refPath': BP}, 'name': n, 'typeName': 'float'})
            T('BlueprintToolsets.BlueprintToolset.SetVariableInstanceEditable', {'blueprint': {'refPath': BP}, 'variableName': n, 'bInstanceEditable': True})
    print('VARS', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:120]); sys.exit()
def K(f): return BQ + 'KismetMathLibrary.' + f + BQ
def S(v): return '(' + BQ + 'self.' + v + BQ + ')'
def SOCK(c, b): return '(%sSceneComponent.GetSocketLocation%s %s "%s")' % (BQ, BQ, S(c), b)
FWD = '(%sself.GetActorForwardVector%s)' % (BQ, BQ); VEL = '(%sself.GetVelocity%s)' % (BQ, BQ); SP = '(%s %s)' % (K('VSizeXY'), VEL)
rv = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': ''})['content']['returnValue']; d = rv['dsl']; L = d.split(NL)
if 'self.CR_Keep' + BQ in d: print('R22B already'); sys.exit()
edits = []
for s in ('l', 'r'):
    m = [x for x in L if x.strip().startswith('(set %s/Game/Sphirus/Player/GASP/ABP_Sph_Body_GASP.LedgeT%s%s ' % (BQ, s.upper(), BQ))]; assert len(m) == 1; ln = m[0]
    old = '(* %s %s)' % (FWD, S('CR_Back')); assert ln.count(old) == 1, ln.count(old)
    off = '(%s (- %s %s) %s)' % (K('Dot_VectorVector'), SOCK('Mesh', 'hand_' + s), SOCK('Mesh', 'pelvis'), FWD)
    edits.append({'oldString': ln, 'newString': ln.replace(old, '(* %s (%s (- %s %s) 0.0 %s))' % (FWD, K('FClamp'), off, S('CR_Keep'), S('CR_Back')))})
m = [x for x in L if x.strip().startswith('(set %sself.CR_A%s ' % (BQ, BQ))]; assert len(m) == 1; ln = m[0]; ind = ln[:len(ln) - len(ln.lstrip())]
edits.append({'oldString': ln, 'newString': ln + NL + ind + '(set %s/Game/Sphirus/Player/Motion/AC_Sph_Motion.ClipMin%s (%s %s %s (%sself.bIsCrouched%s)) %s)' % (BQ, BQ, K('SelectFloat'), S('CR_ClipMin'), S('CR_ClipMin0'), BQ, BQ, S('SphMotion'))})
m = [x for x in L if 'self.ST_On' + BQ in x and x.strip().startswith('(if (and (and (> ')]; assert len(m) == 1, len(m); ln = m[0]
old = '(> %s %s)' % (SP, S('ST_V')); assert ln.count(old) == 1, ln.count(old)
edits.append({'oldString': ln, 'newString': ln.replace(old, '(and (> %s %s) (>= %s 2))' % (SP, S('ST_V'), S('GR_GaitSel')))})
for e in edits: assert d.count(e['oldString']) == 1, e['oldString'][:100]
r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rv['revision'], 'scope': '', 'edits': edits})
print('EDIT', len(edits), 'ok' if not (isinstance(r2, dict) and r2.get('isError')) else str(r2)[:2500])
print('R22B', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:400])

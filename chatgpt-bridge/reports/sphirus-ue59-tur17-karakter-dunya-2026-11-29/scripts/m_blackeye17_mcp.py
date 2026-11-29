# m_blackeye17_mcp.py (MCP, in-memory): round 17 camera - Black Eye inside the single camera owner AC_Sph_Camera (no parallel camera).
# Existing contracts: CtxBegin(Target, Kind, Point, ContactT) / CtxEnd (station framing; mask bench = Kind 20 from BP_GR_MaskBench),
# ResPulse(Intensity, Hold) / ResStop (resonance envelope). Black Eye v2 shake class /Black_Eye/Content/BP_CameraShake_Handheld_Mild:
#  - mask inspection (CtxBegin Kind 20): handheld mild at BE_InspShake (subtle breathing hold on the close work frame), stopped at CtxEnd;
#  - resonance: handheld mild at Intensity x BE_ResShake on every ResPulse (event-bound, measured scale), stopped by ResStop.
# Scales are 0 by default (no change) until tested.
import json, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'ClaudeUnreal_20261105')); import umcp; umcp.init()
umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
NL = chr(10); BQ = chr(96); PA = '/Game/Sphirus/Player/Camera/AC_Sph_Camera'; BP = PA + '.AC_Sph_Camera'
have = json.dumps(T('BlueprintToolsets.BlueprintToolset.ListVariables', {'blueprint': {'refPath': BP}}))
for n in ('BE_InspShake', 'BE_ResShake'):
    if '"%s"' % n not in have:
        T('BlueprintToolsets.BlueprintToolset.AddVariable', {'blueprint': {'refPath': BP}, 'name': n, 'typeName': 'float'})
        T('BlueprintToolsets.BlueprintToolset.SetVariableInstanceEditable', {'blueprint': {'refPath': BP}, 'variableName': n, 'bInstanceEditable': True})
T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False})
SH = '"/Black_Eye/Content/BP_CameraShake_Handheld_Mild.BP_CameraShake_Handheld_Mild_C"'
PC = '(%sGameplayStatics.GetPlayerController%s 0)' % (BQ, BQ)
def S(v): return '(' + BQ + 'self.' + v + BQ + ')'
PCM = '(%sGameplayStatics.GetPlayerCameraManager%s 0)' % (BQ, BQ)
START = lambda scale: '(%sPlayerCameraManager.StartCameraShake%s :%sself%s %s :%sShakeClass%s %s :%sScale%s %s)' % (BQ, BQ, BQ, BQ, PCM, BQ, BQ, SH, BQ, BQ, scale)
STOP = '(%sPlayerController.ClientStopCameraShake%s %s %s false)' % (BQ, BQ, PC, SH)
def read():
    r = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': ''}); return r['content']['returnValue']
def edit(old, new, tag):
    rv = read(); c = rv['dsl'].count(old)
    if c != 1: print('SKIP', tag, c); return False
    r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rv['revision'], 'scope': '', 'edits': [{'oldString': old, 'newString': new}]})
    ok = not (isinstance(r2, dict) and r2.get('isError')); print('EDIT', tag, 'ok' if ok else str(r2)[:1500]); return ok
rv = read()
if 'PlayerCameraManager.StartCameraShake' in rv['dsl']: print('BLACKEYE17 already'); sys.exit()
o = '  (set ' + BQ + 'self.CtxActive' + BQ + ' true))'
edit(o, '  (set %sself.CtxActive%s true)%s  (if (and (== Kind 20) (> %s 0.0))%s    %s))' % (BQ, BQ, NL, S('BE_InspShake'), NL, START(S('BE_InspShake'))), 'ctxbegin')
o = '(fn ' + BQ + 'CtxEnd' + BQ + NL + '  (set ' + BQ + 'self.CtxActive' + BQ + ' false)' + NL + '  (set ' + BQ + 'self.CtxContact' + BQ + ' false))'
edit(o, o[:-1] + NL + '  ' + STOP + ')', 'ctxend')
o = '  (set ' + BQ + 'self.ResCool' + BQ
rv = read(); L = rv['dsl'].split(NL); a = [x for x in L if x.startswith(o)]
if len(a) == 1:
    x = a[0]; edit(x, x[:-1] + NL + '  (if (> %s 0.0)%s    %s))' % (S('BE_ResShake'), NL, START('(* Intensity %s)' % S('BE_ResShake'))), 'respulse')
else: print('SKIP respulse', len(a))
o = '(fn ' + BQ + 'ResStop' + BQ + NL + '  (set ' + BQ + 'self.ResHoldT' + BQ + ' 0.0))'
edit(o, o[:-1] + NL + '  ' + STOP + ')', 'resstop')
print('BLACKEYE17', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:400])
print('VERIFY', read()['dsl'].count('BP_CameraShake_Handheld_Mild'))

# m_s01_mcp.py (MCP, in-memory, then compile): crouch-slide for the CMC character (pack slide DBs X_Slides / X_Slide_Exits need it).
# Slide = crouched + on ground + planar speed > SV (momentum carried from run/sprint). While sliding: low ground friction and braking so the
# body glides, and Get_PropertiesForAnimation reports E_MovementMode SLIDING (NewEnumerator6) so the Relaxed chooser picks the slide DBs.
# Scoped reads/edits only (whole-Blueprint DSL reads OOM the editor).
import sys, os
sys.path.insert(0, r'C:\Users\berat\Documents\Unreal Projects\sphirus_UE59\Tools\ClaudeUnreal_20261105'); import umcp; umcp.init(); umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
BQ = chr(96); PA = '/Game/Sphirus/Player/GASP/BP_Sph_GASPCharacter'; BP = PA + '.BP_Sph_GASPCharacter'
SV, FR, BR = 200.0, 0.3, 200.0
CM = '(%sself.CharacterMovement%s)' % (BQ, BQ)
S = ('(and (%sNavMovementComponent.IsCrouching%s %s) (and (%sNavMovementComponent.IsMovingOnGround%s %s) (> (%sKismetMathLibrary.VSizeXY%s (%sMovementComponent.Velocity%s %s)) %.1f)))'
     % (BQ, BQ, CM, BQ, BQ, CM, BQ, BQ, BQ, BQ, CM, SV))
MARK = '%.1f' % SV
def edit(scope, fn):
    r = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': scope}); rv = r['content']['returnValue']; d = rv['dsl']
    if 'IsMovingOnGround' in d and MARK in d and 'IsCrouching' in d: print('S01', scope, 'already'); return
    o, n = fn(d); assert o in d, scope
    r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rv['revision'], 'scope': scope, 'edits': [{'oldString': o, 'newString': n}]})
    print('S01', scope, 'ok' if not (isinstance(r2, dict) and r2.get('isError')) else str(r2)[:900])
def wrap_return(val):
    def f(d):
        line = [x for x in d.split(chr(10)) if x.strip().startswith('(return ')][0]; s = line.index('(return '); dep = 0
        for j in range(s, len(line)):
            dep += {'(': 1, ')': -1}.get(line[j], 0)
            if dep == 0: break
        inner = line[s + len('(return '):j]
        return line, line[:s] + '(return (%sKismetMathLibrary.SelectFloat%s %.1f %s %s))' % (BQ, BQ, val, inner, S) + line[j + 1:]
    return f
def props(d):
    i = d.index(':%sMovementMode%s (select %sEMovementMode%s' % (BQ, BQ, BQ, BQ)); end = d.index('E_MovementMode Enum")', i) + len('E_MovementMode Enum")')
    o = d[i:end]; inner = o[len(':%sMovementMode%s ' % (BQ, BQ)):]
    return o, ':%sMovementMode%s (select %sbool%s %s :%strue%s "NewEnumerator6" :%sfalse%s %s :!type "/Game/Blueprints/Data/E_MovementMode Enum")' % (BQ, BQ, BQ, BQ, S, BQ, BQ, BQ, BQ, inner)
edit('CalculateGroundFriction', wrap_return(FR))
edit('CalculateBrakingDeceleration', wrap_return(BR))
edit('Get_PropertiesForAnimation', props)
edit('CalculateMaxAcceleration', wrap_return(0.0))   # s02: no input acceleration while sliding (CMC re-adds the braked speed under held input)
print('S01 COMPILE', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:300])

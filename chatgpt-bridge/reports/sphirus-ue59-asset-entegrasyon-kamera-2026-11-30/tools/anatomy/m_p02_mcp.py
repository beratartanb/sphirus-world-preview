# m_p02_mcp.py (2026-12-01): BP_HybridA_Player - posture servo off in the air. Measured (j3_gasp): on a standing jump (horizontal speed 0 -> PS_LocoK 1)
# the idle posture channels added +5..+10 deg trunk flexion to the airborne clip pose. PS_LocoK target -> 0 while falling.
import sys
sys.path.insert(0, r'C:\Users\berat\Documents\Unreal Projects\sphirus_UE59\Tools\ClaudeUnreal_20261105'); import umcp; umcp.init(); umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
PA = '/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player'; BP = PA + '.BP_HybridA_Player'; BQ = chr(96)
def q(s): return s.replace("'", BQ)
def sx_end(s, i):
    if s[i] != '(':
        j = i
        while j < len(s) and s[j] not in ' )': j += 1
        return j
    d = 0; j = i; ins = None
    while j < len(s):
        c = s[j]
        if ins:
            if c == ins: ins = None
        elif c in '"' + BQ: ins = c
        elif c == '(': d += 1
        elif c == ')':
            d -= 1
            if d == 0: return j + 1
        j += 1
    raise ValueError('unbalanced')
scope = 'EventGraph/GR_Posture'
r = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': scope}); rv = r['content']['returnValue']; d = rv['dsl']
head = q("(set 'self.PS_LocoK' ('KismetMathLibrary.FInterpTo' ('self.PS_LocoK') ")
lines = [l for l in d.split('\n') if head in l]; assert len(lines) == 1; old = lines[0]
if 'IsFalling' in old: print('P02 already'); sys.exit(0)
a = old.index(head) + len(head); b = sx_end(old, a)
new = old[:a] + q("('KismetMathLibrary.SelectFloat' 0.0 ") + old[a:b] + q(" ('NavMovementComponent.IsFalling' ('self.CharacterMovement')))") + old[b:]
r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rv['revision'], 'scope': scope, 'edits': [{'oldString': old, 'newString': new}]})
print('P02', 'ok' if not (isinstance(r2, dict) and r2.get('isError')) else str(r2)[:900])
print('P02 COMPILE', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:300])

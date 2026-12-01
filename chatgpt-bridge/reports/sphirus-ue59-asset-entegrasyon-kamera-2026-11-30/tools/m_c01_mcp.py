# m_c01_mcp.py: crouch speed = the pack Sneak clips' speed. AC_Sph_Motion writes CharacterMovement.MinAnalogWalkSpeed = min(RcAnalogMin 150, TurnCap)
# every tick, and CMC lets analog input reach MinAnalogWalkSpeed even when it is above MaxWalkSpeedCrouched (131) -> crouch walked at 150.
# Now: crouched -> also capped by MaxWalkSpeedCrouched.
import sys
sys.path.insert(0, r'C:\Users\berat\Documents\Unreal Projects\sphirus_UE59\Tools\ClaudeUnreal_20261105'); import umcp; umcp.init(); umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
BQ = chr(96); PA = '/Game/Sphirus/Player/Motion/AC_Sph_Motion'; BP = PA + '.AC_Sph_Motion'
r = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': ''}); rv = r['content']['returnValue']; d = rv['dsl']
key = '(set %sCharacterMovementComponent.MinAnalogWalkSpeed%s' % (BQ, BQ)
L = [x for x in d.split(chr(10)) if key in x]; print('LINES', len(L)); assert len(L) == 1, L
o = L[0]
if 'MaxWalkSpeedCrouched' in o: print('C01 already'); sys.exit()
i = o.index(key) + len(key) + 1                      # start of the value expression
dep = 0
for j in range(i, len(o)):
    dep += {'(': 1, ')': -1}.get(o[j], 0)
    if dep == 0: break
val = o[i:j + 1]; rest = o[j + 1:]                   # rest = ' (target))...'
tgt = rest.strip()
k = 0; dep = 0
for jj in range(len(tgt)):
    dep += {'(': 1, ')': -1}.get(tgt[jj], 0)
    if dep == 0: k = jj; break
target = tgt[:k + 1]
cap = '(%sKismetMathLibrary.SelectFloat%s (%sCharacterMovementComponent.MaxWalkSpeedCrouched%s %s) 100000.0 (%sNavMovementComponent.IsCrouching%s %s))' % (BQ, BQ, BQ, BQ, target, BQ, BQ, target)
n = o[:i] + '(%sKismetMathLibrary.FMin%s %s %s)' % (BQ, BQ, val, cap) + o[j + 1:]
print('OLD', o.strip()[:300]); print('NEW', n.strip()[:400])
r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rv['revision'], 'scope': '', 'edits': [{'oldString': o, 'newString': n}]})
print('EDIT', 'ok' if not (isinstance(r2, dict) and r2.get('isError')) else str(r2)[:900])
print('COMPILE', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:200])

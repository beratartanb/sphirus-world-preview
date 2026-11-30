# m_r23c_mcp.py (MCP, in-memory): hand-hip guard v3 = contact constraint on the VISIBLE hand (v2's driver-hand + learned-offset estimate
# was 10+ cm off during the swing and made hip-in worse: walk 10 %, hop 13 %).
#  H = visible hand (last evaluated pose, same frame as the visible thigh); crouch base = round-22 driver-hand crouch target (weight CR_A);
#  base = lerp(H, crouch target, CR_A); push = out of the visible thigh segment by HG_R - d (direction thigh -> hand, horizontal);
#  target = base + push + velocity x dt (the world target is read after this frame's movement). Weight HG_A by distance.
#  A hand that drifts into the hip is held on the hip surface; outside the band it is released.
import json, sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'ClaudeUnreal_20261105')); import umcp; umcp.init(); umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
NL = chr(10); BQ = chr(96); PA = '/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player'; BP = PA + '.BP_HybridA_Player'
def K(f): return BQ + 'KismetMathLibrary.' + f + BQ
def S(v): return '(' + BQ + 'self.' + v + BQ + ')'
def SET(v, e): return '(set %sself.%s%s %s)' % (BQ, v, BQ, e)
def MV(x, y, z): return '(%s %s %s %s)' % (K('MakeVector'), x, y, z)
def SOCK(c, b): return '(%sSceneComponent.GetSocketLocation%s %s "%s")' % (BQ, BQ, S(c), b)
def DOT(a, b): return '(%s %s %s)' % (K('Dot_VectorVector'), a, b)
DT = '(%s %s 0.004 0.05)' % (K('FClamp'), S('GR_PDt'))
FWD = '(%sself.GetActorForwardVector%s)' % (BQ, BQ); RT = '(%sself.GetActorRightVector%s)' % (BQ, BQ); VEL = '(%sself.GetVelocity%s)' % (BQ, BQ)
rv = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': ''})['content']['returnValue']; d = rv['dsl']; L = d.split(NL)
if 'm_r23c' in d or ('self.HG_CL' + BQ not in d): print('R23C: unexpected state'); sys.exit()
blk = [i for i, x in enumerate(L) if any(x.strip().startswith(SET(v, '')[:-2]) for v in ('HG_CL', 'HG_TL', 'HG_AL', 'HG_CR', 'HG_TR', 'HG_AR'))]
assert len(blk) == 8 and blk == list(range(blk[0], blk[0] + 8)), blk
b = L[blk[0]][:len(L[blk[0]]) - len(L[blk[0]].lstrip())]; new = []
for s, sg in (('L', '1.0'), ('R', '-1.0')):
    hs = s.lower(); HD = SOCK('Mesh', 'hand_' + hs); HV = SOCK('Manny', 'hand_' + hs)
    pull = '(%s (- %s %s) 0.0 %s)' % (K('FClamp'), DOT('(- %s %s)' % (HD, SOCK('Mesh', 'pelvis')), FWD), S('CR_Keep'), S('CR_Back'))
    CT = '(+ (+ (- %s (* %s %s)) (* %s (* %s %s))) %s)' % (HD, FWD, pull, RT, sg, S('CR_In'), MV('0.0', '0.0', '(* -1.0 %s)' % S('CR_Dn')))
    new.append(b + SET('HG_T' + s, '(%s %s %s %s)' % (K('VLerp'), HV, CT, S('CR_A'))))
    A = '(+ %s %s)' % (SOCK('Manny', 'thigh_' + hs), MV('0.0', '0.0', S('HG_Up'))); B = SOCK('Manny', 'calf_' + hs)
    V = '(- %s (%s %s %s %s))' % (S('HG_T' + s), K('FindClosestPointOnSegment'), S('HG_T' + s), A, B)
    DIR = '(%s (%s %s) (* %s (* -1.0 %s)) (> (%s %s) 0.5))' % (K('SelectVector'), K('Vector_Normal2D'), V, RT, sg, K('VSizeXY'), V)
    new.append(b + SET('HG_A' + s, '(%s %s (* %s (%s (%s %s) %s (+ %s 4.0) 1.0 0.0)) %s %s)' % (K('FInterpTo'), S('HG_A' + s), S('HG_On'), K('MapRangeClamped'), K('VSize'), V, S('HG_R'), S('HG_R'), DT, S('HG_Rate'))))
    new.append(b + SET('HG_T' + s, '(+ (+ %s (* %s (* (%s 0.0 (- %s (%s %s))) %s))) (* %s %s))' % (S('HG_T' + s), DIR, K('FMax'), S('HG_R'), K('VSize'), V, S('HG_K'), VEL, DT)))
old = NL.join(L[blk[0]:blk[0] + 8]); assert d.count(old) == 1
r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rv['revision'], 'scope': '', 'edits': [{'oldString': old, 'newString': NL.join(new)}]})
print('EDIT', 'ok' if not (isinstance(r2, dict) and r2.get('isError')) else str(r2)[:2500])
print('R23C', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:400])

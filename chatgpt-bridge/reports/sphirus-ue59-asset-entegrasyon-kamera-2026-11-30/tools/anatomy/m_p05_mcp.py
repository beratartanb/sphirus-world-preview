# m_p05_mcp.py (2026-12-01, visual pass): BP_HybridA_Player - during traversal (TZ_W) the visible hand takes the WORLD ROTATION of the driver hand.
# Measured (v0_pole, g4_braced, t1_ladder): the visible hand rotation is 21-33 deg (max 106-144) away from the driver hand while the hand IK pins the
# position (TwoBoneIK keeps the hand rotation relative to the re-solved forearm) - a hand on a rung / ledge is turned off its contact. Walking: 4-8 deg.
# PalmL / PalmR (world-space replace, the existing palm owner) = driver hand rotation, PalmAL / PalmAR >= TZ_W.
import sys
sys.path.insert(0, r'C:\Users\berat\Documents\Unreal Projects\sphirus_UE59\Tools\ClaudeUnreal_20261105'); import umcp; umcp.init(); umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
PA = '/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player'; BP = PA + '.BP_HybridA_Player'; BQ = chr(96); ABP = '/Game/Sphirus/Player/GASP/ABP_Sph_Body_GASP.'
def q(s): return s.replace("'", BQ)
def P(*a): print(*a, flush=True)
S = 'EventGraph/GR_Contact'
def sx_end(s, i):
    d = 0; j = i; ins = None
    while j < len(s):
        c = s[j]
        if ins:
            if c == ins and s[j - 1] != chr(92): ins = None
        elif c in '"' + BQ: ins = c
        elif c == '(': d += 1
        elif c == ')':
            d -= 1
            if d == 0: return j + 1
        j += 1
    raise ValueError('unbalanced')
def edit(name, wrap, mark):
    r = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': S}); rv = r['content']['returnValue']; d = rv['dsl']
    head = q("(set '%s%s' " % (ABP, name)); lines = [l for l in d.split('\n') if head in l]; assert len(lines) == 1, (name, len(lines)); old = lines[0]
    if mark in old: P('P05', name, 'already'); return
    a = old.index(head) + len(head); b = sx_end(old, a); new = old[:a] + wrap(old[a:b]) + old[b:]
    r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rv['revision'], 'scope': S, 'edits': [{'oldString': old, 'newString': new}]})
    P('P05', name, 'ok' if not (isinstance(r2, dict) and r2.get('isError')) else str(r2)[:1200])
for X, s in (('L', 'l'), ('R', 'r')):
    rot = q("('SceneComponent.GetSocketRotation' ('self.Mesh') \"hand_%s\")" % s)
    edit('Palm' + X, lambda v, rot=rot: q("('KismetMathLibrary.SelectRotator' ") + rot + ' ' + v + q(" (> ('self.TZ_W') 0.02))"), 'GetSocketRotation' + BQ + ' (' + BQ + 'self.Mesh')
    edit('PalmA' + X, lambda v: q("('KismetMathLibrary.FMax' ('self.TZ_W') ") + v + ')', q("('KismetMathLibrary.FMax' ('self.TZ_W') ('KismetMathLibrary.SelectFloat' ('self.ES_A"))
P('P05 COMPILE', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:300])

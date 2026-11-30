# m_r19b_mcp.py (MCP, in-memory, ONE read + ONE edit right after a relaunch): air ledge catch never fired (r19_cj300c: top 300 found,
# LG_Dist 13 < snap 90). The room check sweeps a radius-25 capsule at LG_C + N x 5, but LG_C sits LG_HandBack (17) in front of the face
# -> the check capsule starts 22 cm from the wall, penetrates 3 cm and always reports "blocked". The check now runs LG_RoomOff cm out
# (default 12 -> 29 cm from the face); the hang capsule target itself (LG_C) is unchanged.
# Second bug, hidden by the first (r19_cj300d): the top search starts LG_Up above the wall hit; under a high top it starts INSIDE the
# wall and the initial-overlap hit (normal up) became a fake ledge 70 cm below the real top -> catch at take-off, drop. Initial-overlap
# hits are rejected now (same rule as the TA scan).
import json, sys, os
OFF = '--offline' in sys.argv
if not OFF:
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'ClaudeUnreal_20261105')); import umcp; umcp.init()
    umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
NL = chr(10); BQ = chr(96); PA = '/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player'; BP = PA + '.BP_HybridA_Player'
if not OFF:
    have = json.dumps(T('BlueprintToolsets.BlueprintToolset.ListVariables', {'blueprint': {'refPath': BP}}))
    if '"LG_RoomOff"' not in have:
        T('BlueprintToolsets.BlueprintToolset.AddVariable', {'blueprint': {'refPath': BP}, 'name': 'LG_RoomOff', 'typeName': 'float'})
        T('BlueprintToolsets.BlueprintToolset.SetVariableInstanceEditable', {'blueprint': {'refPath': BP}, 'variableName': 'LG_RoomOff', 'bInstanceEditable': True})
        T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False})
def S(v): return '(' + BQ + 'self.' + v + BQ + ')'
rv = {'dsl': open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'Saved', 'UE59Work', 'r19', 'pawn_dsl.txt'), encoding='utf8').read(), 'revision': ''} if OFF else T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': ''})['content']['returnValue']
d = rv['dsl']; L = d.split(NL)
if 'self.LG_RoomOff' + BQ in d: print('R19B already'); sys.exit()
old5 = '(+ %s (* %s 5.0)) (+ %s (* %s 6.0)) 25.0 60.0)' % (S('LG_C'), S('LG_N'), S('LG_C'), S('LG_N'))
m = [x for x in L if old5 in x]; assert len(m) == 1, len(m); line = m[0]
new5 = '(+ %s (* %s %s)) (+ %s (* %s (+ %s 1.0))) 25.0 60.0)' % (S('LG_C'), S('LG_N'), S('LG_RoomOff'), S('LG_C'), S('LG_N'), S('LG_RoomOff'))
edits = [{'oldString': line, 'newString': line.replace(old5, new5)}]
import re
bl = [i for i, x in enumerate(L) if x.strip().startswith('(bind (_outhit_') and '(%s.LG_Up%s)' % ('self', '') not in x and ('(' + BQ + 'self.LG_Up' + BQ + ')') in x]
assert len(bl) == 1, len(bl)
oh, rvn = re.match(r'\s*\(bind \((_outhit_\d+) (_returnvalue_\d+)\)', L[bl[0]]).groups()
HB = '(%sGameplayStatics.BreakHitResult%s %s)' % (BQ, BQ, oh)
oldc = '(if (and %s (> (.z (%s.ImpactNormal%s %s)) 0.7))' % (rvn, BQ, BQ, HB)
m2 = [L[bl[0] + 1]] if L[bl[0] + 1].strip() == oldc else []; assert len(m2) == 1, (oldc, L[bl[0] + 1][:200])
edits.append({'oldString': m2[0], 'newString': m2[0].replace(oldc, '(if (and (and %s (> (.z (%s.ImpactNormal%s %s)) 0.7)) (not (%s.bInitialOverlap%s %s)))' % (rvn, BQ, BQ, HB, BQ, BQ, HB))})
for e in edits: assert d.count(e['oldString']) == 1
if OFF: [print('DRY', e['newString'].strip()[:260]) for e in edits]; sys.exit()
r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rv['revision'], 'scope': '', 'edits': edits})
print('EDIT', len(edits), 'ok' if not (isinstance(r2, dict) and r2.get('isError')) else str(r2)[:2000])
print('R19B', str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:400])

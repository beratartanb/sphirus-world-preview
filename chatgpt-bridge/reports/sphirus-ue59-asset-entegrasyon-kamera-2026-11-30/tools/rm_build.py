# rm_build.py: build exact-string removal edits for the pawn's own (replaced) movement systems from pawn.dsl -> rm_edits.json
import re, json
exec(open('tick_an.py').read().split("s = d.index")[0])
edits = []; report = []
def stmts_of(head):
    s = d.index(head); e = span(d, s); body = d[s:e + 1]; return body, children(body)
def drop(head, idxs, tag):
    body, st = stmts_of(head)
    for k in idxs:
        a, b = st[k]; t = body[a:b]
        assert d.count(t) == 1, (tag, k, d.count(t))
        edits.append({'oldString': t, 'newString': '_'}); report.append((tag, k, len(t), t[:70]))
TICK = '(event `self.ReceiveTick`'
body, st = stmts_of(TICK)
rm_tick = [39, 40, 42, 48, 49, 50, 51, 52, 102, 103, 110, 117, 118, 119, 120, 121, 123]
# bind 27 only if its name is used solely inside removed statements
b27 = body[st[27][0]:st[27][1]]; nm = re.match(r'\(bind (\S+)', b27).group(1)
users = [k for k, (a, c) in enumerate(st) if k != 27 and re.search(re.escape(nm) + r'\b', body[a:c])]
if set(users) <= set(rm_tick): rm_tick.append(27)
report.append(('bind27', nm, users))
drop(TICK, sorted(rm_tick), 'tick')
drop('(event `self.OnLanded`', [3], 'landed')
drop('(event `GR_Posture`', [95, 96], 'posture')
drop('(event `GR_Contact`', [88], 'contact')
drop('(event `GR_RotRatePre`', [0], 'rotrate')
# input events
m = re.search(r'\(event `EnhancedInput[^`]*IA_Sph_Crouch`', d); s = m.start(); e = span(d, s); cb = d[s:e + 1]
a = cb.index('(:`Started`'); bb = span(cb, a); old = cb[a:bb + 1]
edits.append({'oldString': old, 'newString': '(:`Started`\n    (if (`self.bIsCrouched`)\n      (`self.UnCrouch`)\n      (else\n        (`self.Crouch`))))'}); report.append(('crouch', len(old)))
m = re.search(r'\(event `EnhancedInput[^`]*IA_Sph_Jump`', d); s = m.start(); e = span(d, s); jb = d[s:e + 1]
for pat in ['(if (and (and (> (`self.TA_Ok`)', '(set `self.LG_Jump`', '(set `self.TA_Assist`', '(if (> (`self.GR_JumpMont`) 0.5)']:
    a = jb.index(pat); bb = span(jb, a); old = jb[a:bb + 1]; assert d.count(old) == 1, pat
    edits.append({'oldString': old, 'newString': '_'}); report.append(('jump', pat, len(old)))
json.dump(edits, open('rm_edits.json', 'w', encoding='utf-8'))
for r in report: print(r)
print('EDITS', len(edits), sum(len(x['oldString']) for x in edits))

import re
BS = chr(92)
d = open('pawn.dsl', encoding='utf-8').read()
def span(text, s):
    dep = 0; i = s
    while i < len(text):
        c = text[i]
        if c == '"':
            i += 1
            while text[i] != '"': i += 2 if text[i] == BS else 1
        elif c == '(': dep += 1
        elif c == ')':
            dep -= 1
            if dep == 0: return i
        i += 1
def children(text, depth_target=2):
    out = []; dep = 0; st = None; i = 0
    while i < len(text):
        c = text[i]
        if c == '"':
            i += 1
            while text[i] != '"': i += 2 if text[i] == BS else 1
        elif c == '(':
            dep += 1
            if dep == depth_target: st = i
        elif c == ')':
            if dep == depth_target: out.append((st, i + 1))
            dep -= 1
        i += 1
    return out
s = d.index('(event `self.ReceiveTick`'); e = span(d, s); body = d[s:e + 1]
open('tick.dsl', 'w', encoding='utf-8').write(body)
st = children(body)
print('tick stmts', len(st), 'len', len(body))
flags = ['LG_', 'WR_', 'TA_', 'HC_', 'FL_', 'MS_', 'MC_', 'BR_']
for k, (a, b) in enumerate(st):
    t = body[a:b]
    fl = {f: len(re.findall(r'self\.' + f, t)) for f in flags}; fl = {x: y for x, y in fl.items() if y}
    if fl: print(k, b - a, fl, t[:140].replace(chr(10), ' '))

# m_stepbob17c_mcp.py (MCP, in-memory, debug): SB_D1 = (pelvis z - SB_LP), SB_D2 = speed/enclosure gate, SB_D3 = state gate (1/0),
# written right after SB_Z, to find which factor keeps SB_Z at 0.
import json, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'ClaudeUnreal_20261105')); import umcp; umcp.init()
umcp.tool('list_toolsets', {})
def T(full, args): ts, nm = full.rsplit('.', 1); return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': args})
NL = chr(10); BQ = chr(96); PA = '/Game/Sphirus/Player/Camera/AC_Sph_Camera'; BP = PA + '.AC_Sph_Camera'
have = json.dumps(T('BlueprintToolsets.BlueprintToolset.ListVariables', {'blueprint': {'refPath': BP}}))
for n in ('SB_D1', 'SB_D2', 'SB_D3'):
    if '"%s"' % n not in have: T('BlueprintToolsets.BlueprintToolset.AddVariable', {'blueprint': {'refPath': BP}, 'name': n, 'typeName': 'float'})
T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False})
rv = T('BlueprintToolsets.BlueprintDslToolset.Read', {'assetPath': PA, 'scope': ''})['content']['returnValue']; L = rv['dsl'].split(NL)
a = [x for x in L if x.startswith('    (set ' + BQ + 'self.SB_Z' + BQ)]; assert len(a) == 1; a = a[0]
i = a.index('(' + BQ + 'KismetMathLibrary.SelectFloat' + BQ + ' ') + len('(' + BQ + 'KismetMathLibrary.SelectFloat' + BQ + ' ')
# split the SelectFloat args: value expr, 0.0, gate expr
def sexp(s, j):
    d = 0
    for k in range(j, len(s)):
        if s[k] == '(': d += 1
        elif s[k] == ')':
            d -= 1
            if d == 0: return s[j:k + 1], k + 1
    raise ValueError
val, j = sexp(a, i); j += len(' 0.0 '); gate, _ = sexp(a, j)
# val = (* (* (- PZ LP) K) G)
inner, k = sexp(val, 3); g, _ = sexp(val, k + 1)
d1 = inner[3:inner.rindex(' (' + BQ + 'self.SB_K')] if False else sexp(inner, 3)[0]
SEL = BQ + 'KismetMathLibrary.SelectFloat' + BQ
blk = ['    (set %sself.SB_D1%s %s)' % (BQ, BQ, d1), '    (set %sself.SB_D2%s %s)' % (BQ, BQ, g), '    (set %sself.SB_D3%s (%s 1.0 0.0 %s))' % (BQ, BQ, SEL, gate)]
print('\n'.join(x[:300] for x in blk))
r2 = T('BlueprintToolsets.BlueprintDslToolset.Edit', {'assetPath': PA, 'revision': rv['revision'], 'scope': '', 'edits': [{'oldString': a, 'newString': a + NL + NL.join(blk)}]})
print('EDIT', 'ok' if not (isinstance(r2, dict) and r2.get('isError')) else str(r2)[:1200])
print(str(T('BlueprintToolsets.BlueprintToolset.CompileBlueprint', {'blueprint': {'refPath': BP}, 'bWarningsAsErrors': False}))[:200])

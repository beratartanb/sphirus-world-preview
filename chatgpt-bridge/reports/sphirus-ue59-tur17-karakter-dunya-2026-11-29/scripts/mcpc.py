# mcpc.py <server: uecp|nwiro> <method|tool> [json args]  - minimal MCP-over-HTTP client for the local CoPilot (:30000, bearer token from
# %LOCALAPPDATA%/UECP/session_token.txt) and Nwiro Integration Kit (:5353) servers. Prints the JSON result (tools/list -> names only with --names).
import json, os, sys, urllib.request
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
SRV = {'uecp': 'http://127.0.0.1:30000/mcp', 'nwiro': 'http://127.0.0.1:5353/mcp'}
def call(server, method, params=None, sid=None):
    h = {'Content-Type': 'application/json', 'Accept': 'application/json, text/event-stream'}
    if server == 'uecp': h['Authorization'] = 'Bearer ' + open(os.path.expandvars(r'%LOCALAPPDATA%\UECP\session_token.txt')).read().strip()
    if sid: h['Mcp-Session-Id'] = sid
    body = json.dumps({'jsonrpc': '2.0', 'id': 1, 'method': method, 'params': params or {}}).encode()
    r = urllib.request.urlopen(urllib.request.Request(SRV[server], body, h), timeout=600)
    txt = r.read().decode('utf8', 'replace'); sid = r.headers.get('Mcp-Session-Id') or sid
    if txt.lstrip().startswith('event:') or 'data:' in txt[:20]:
        txt = '\n'.join(l[5:] for l in txt.splitlines() if l.startswith('data:'))
    return json.loads(txt), sid
def session(server):
    res, sid = call(server, 'initialize', {'protocolVersion': '2025-06-18', 'capabilities': {}, 'clientInfo': {'name': 'claude-sphirus', 'version': '1'}})
    try: call(server, 'notifications/initialized', {}, sid)
    except Exception: pass
    return sid
def tool(server, name, args, sid=None):
    sid = sid or session(server)
    res, _ = call(server, 'tools/call', {'name': name, 'arguments': args}, sid)
    return res
if __name__ == '__main__':
    srv, what = sys.argv[1], sys.argv[2]; args = json.loads(sys.argv[3]) if len(sys.argv) > 3 and not sys.argv[3].startswith('--') else {}
    sid = session(srv)
    if what == 'tools/list':
        res, _ = call(srv, 'tools/list', {}, sid); tl = res['result']['tools']
        if '--names' in sys.argv: print('\n'.join('%s | %s' % (t['name'], t.get('description', '')[:150].replace('\n', ' ')) for t in tl))
        else: print(json.dumps(tl, indent=1))
    else:
        r = tool(srv, what, args, sid)
        out = r.get('result', r)
        if isinstance(out, dict) and 'content' in out:
            for c in out['content']:
                print(c.get('text', json.dumps(c))[:200000])
        else: print(json.dumps(out, indent=1)[:200000])

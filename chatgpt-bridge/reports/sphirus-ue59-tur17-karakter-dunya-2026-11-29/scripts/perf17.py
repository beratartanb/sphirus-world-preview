# perf17.py <label> [n]: PIE frame timing sample via Epic MCP (StartPIE -> n x GetFrameTimings every 0.25 s -> StopPIE). Editor window is
# brought to front first (background editor throttles). Output Saved/UE59Work/r17/perf_<label>.json with medians / p95.
import sys, os, json, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'ClaudeUnreal_20261105')); import umcp; umcp.init(); umcp.tool('list_toolsets', {})
def T(ts, nm, a): return umcp.tool('call_tool', {'toolset_name': ts, 'tool_name': nm, 'arguments': a})
lab = sys.argv[1]; n = int(sys.argv[2]) if len(sys.argv) > 2 else 40
T('SlateInspectorToolset.SlateInspectorToolset', 'Windows', {'action': 'select', 'index': 0})
print('START', str(T('EditorToolset.EditorAppToolset', 'StartPIE', {}))[:200]); time.sleep(8)
rows = []
for i in range(n):
    r = T('PerfToolset.StatsToolset', 'GetFrameTimings', {}); rows.append(r.get('content', {}).get('returnValue', r) if isinstance(r, dict) else r); time.sleep(0.25)
print('STOP', str(T('EditorToolset.EditorAppToolset', 'StopPIE', {}))[:120])
json.dump(rows, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'Saved', 'UE59Work', 'r17', 'perf_%s.json' % lab), 'w'), indent=1)
print('SAMPLE', json.dumps(rows[0])[:800])

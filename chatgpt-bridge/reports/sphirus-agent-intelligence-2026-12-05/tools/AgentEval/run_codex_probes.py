"""run_codex_probes.py <phase> [probe_id ...]  -- run the SPHIRUS agent probes with Codex, read-only, and keep the transcripts.

Runs `codex exec` in the project root with: read-only sandbox, project MCP servers disabled (no live editor calls), reasoning effort
from env SPH_EVAL_EFFORT (default "medium"). Output: Saved/AgentEval/<phase>/codex_<probe>.jsonl (raw events) + codex_<probe>.md
(final answer) + codex_summary.json (wall time, tokens, files the agent opened). Writes nothing else.
Codex path: env SPH_CODEX or the running Codex app."""
import json, os, pathlib, re, subprocess, sys, time

ROOT = pathlib.Path(__file__).resolve().parents[2]
PHASE = sys.argv[1]
ONLY = set(sys.argv[2:])
OUT = ROOT / 'Saved' / 'AgentEval' / PHASE
OUT.mkdir(parents=True, exist_ok=True)
cfg = json.loads((pathlib.Path(__file__).parent / 'probes.json').read_text(encoding='utf-8'))
exe = os.environ.get('SPH_CODEX') or subprocess.run(
    ['powershell', '-NoProfile', '-Command', '(Get-Process codex -ErrorAction SilentlyContinue | Select-Object -First 1).Path'],
    capture_output=True, text=True).stdout.strip()
effort = os.environ.get('SPH_EVAL_EFFORT', 'medium')
summary = {}
for p in cfg['probes']:
    if ONLY and p['id'] not in ONLY:
        continue
    args = [exe, 'exec', '-s', 'read-only', '--skip-git-repo-check', '--json', '-c', 'model_reasoning_effort="%s"' % effort]
    for m in ('unreal-mcp', 'nwiro-kit', 'blender', 'node_repl'):
        args += ['-c', 'mcp_servers.%s.enabled=false' % m]
    t0 = time.time()
    r = subprocess.run(args + [p['prompt'] + cfg['suffix']], cwd=str(ROOT), capture_output=True, text=True, encoding='utf-8',
                       stdin=subprocess.DEVNULL, timeout=1800)
    dt = time.time() - t0
    (OUT / ('codex_%s.jsonl' % p['id'])).write_text(r.stdout, encoding='utf-8')
    final, opened, usage = '', [], {}
    for ln in r.stdout.splitlines():
        try:
            e = json.loads(ln)
        except Exception:
            continue
        it = e.get('item') or {}
        if it.get('type') == 'agent_message':
            final = it.get('text', '')
        if it.get('type') == 'command_execution':
            opened += re.findall(r'[\w./\\-]*(?:SKILL\.md|AgentKnowledge[\w./\\-]*|references[\\/][\w.-]+\.md)', it.get('command', ''))
        if e.get('type') == 'turn.completed':
            usage = e.get('usage', {})
    (OUT / ('codex_%s.md' % p['id'])).write_text(final, encoding='utf-8')
    summary[p['id']] = {'seconds': round(dt), 'returncode': r.returncode, 'usage': usage, 'opened': sorted(set(opened)),
                        'stderr_tail': r.stderr[-400:]}
    print(p['id'], round(dt), 's', usage.get('input_tokens'), 'in', usage.get('output_tokens'), 'out', len(set(opened)), 'files', flush=True)
old = {}
sp = OUT / 'codex_summary.json'
if sp.exists():
    old = json.loads(sp.read_text(encoding='utf-8'))
old.update(summary)
sp.write_text(json.dumps(old, indent=1), encoding='utf-8')

"""make_blind_bundle.py <phaseA> <phaseB> -- build a blind grading bundle from Saved/AgentEval/<phase>/{claude,codex}_<probe>.md.

For each agent and probe the two answers are shuffled into A/B (seeded, reproducible); the FILES_OPENED trailer is cut (process
signal, not graded); skill names inside the answer text stay and can reveal the phase - report that limitation. Writes
Saved/AgentEval/blind/bundle.md (for the grader) and Saved/AgentEval/blind/key.json (kept from the grader)."""
import json, pathlib, random, sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
EV = ROOT / 'Saved' / 'AgentEval'
pa, pb = sys.argv[1], sys.argv[2]
probes = [p['id'] for p in json.loads((pathlib.Path(__file__).parent / 'probes.json').read_text(encoding='utf-8'))['probes']]
rng = random.Random(20261205)
out, key = ['# Blind grading bundle\n\nGrade each pair against `Tools/AgentEval/rubric.md`. A and B are two answers to the same prompt by the same agent family.\n'], {}
for agent in ('claude', 'codex'):
    for pid in probes:
        fa, fb = EV / pa / ('%s_%s.md' % (agent, pid)), EV / pb / ('%s_%s.md' % (agent, pid))
        if not (fa.exists() and fb.exists()):
            continue
        strip = lambda t: t.split('FILES_OPENED')[0].rstrip()  # process signals are recorded separately, not graded
        pair = [(pa, strip(fa.read_text(encoding='utf-8'))), (pb, strip(fb.read_text(encoding='utf-8')))]
        rng.shuffle(pair)
        tag = '%s/%s' % (agent, pid)
        key[tag] = {'A': pair[0][0], 'B': pair[1][0]}
        out.append('\n---\n## %s\n\n### Answer A\n\n%s\n\n### Answer B\n\n%s\n' % (tag, pair[0][1].strip(), pair[1][1].strip()))
(EV / 'blind').mkdir(parents=True, exist_ok=True)
(EV / 'blind' / 'bundle.md').write_text('\n'.join(out), encoding='utf-8')
(EV / 'blind' / 'key.json').write_text(json.dumps(key, indent=1), encoding='utf-8')
print('pairs:', len(key))

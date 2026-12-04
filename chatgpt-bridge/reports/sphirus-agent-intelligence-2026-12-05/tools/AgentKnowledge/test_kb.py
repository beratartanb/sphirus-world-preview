"""test_kb.py -- self-test for the SPHIRUS knowledge tools (read-only; never writes the inbox).
Checks: (1) the validator refuses entries that would store a failure or a guess as truth, (2) it accepts well-formed ones,
(3) kb_recall finds the seeded 2026-12-05 entries for their topics and flags failed knowledge, (4) kb_check passes on the inbox.
Exit 0 = all pass."""
import subprocess, sys, pathlib
try:
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
except Exception:
    pass
from kb_common import parse_line, validate

HERE = pathlib.Path(__file__).parent
ok = True


def check(name, cond):
    global ok
    print('%s  %s' % ('PASS' if cond else 'FAIL', name))
    ok = ok and cond


def entry(cat, status, stmt, ev='Docs/x.md', rule='-'):
    return parse_line('2026-12-05 | test | %s | %s | area | %s | %s | %s' % (cat, status, stmt, ev, rule))


check('refuse FAILED without a cause', bool(validate(entry('FAILED', 'VERIFIED', 'tried raising stiffness', rule='-'))))
check('refuse FAILED whose rule reads as a positive instruction', bool(validate(entry('FAILED', 'VERIFIED', 'stiffness hid slide because cause upstream', rule='use stiffness 0.9'))))
check('refuse VERIFIED HYPOTHESIS', bool(validate(entry('HYPOTHESIS', 'VERIFIED', 'maybe tick order'))))
check('refuse VERIFIED FACT without evidence', bool(validate(entry('FACT', 'VERIFIED', 'engine does X', ev='-'))))
check('refuse PREFERENCE without the user words', bool(validate(entry('PREFERENCE', 'VERIFIED', 'user likes calm UI'))))
check('accept FAILED with cause and do-not-repeat rule', not validate(entry('FAILED', 'VERIFIED', 'world pin reverted because one-frame lag gave 20-43 cm errors', rule='do not repeat without a lag-free target')))
check('accept CANDIDATE HYPOTHESIS', not validate(entry('HYPOTHESIS', 'CANDIDATE', 'slide comes from tick order', rule='test with variable dt')))

py = sys.executable


def recall(*words):
    return subprocess.run([py, str(HERE / 'kb_recall.py')] + list(words) + ['--top', '5'], capture_output=True, text=True, encoding='utf-8').stdout


r = recall('LaunchCharacter', 'catch', 'step')
check('recall: catch-step solution ranks first', 'SOLUTION/VERIFIED' in r.split('\n\n')[1] if '\n\n' in r else False)
r = recall('ragdoll', 'attached', 'capsule', 'teleport')
check('recall: attached-mesh failure found and flagged', 'FAILED/VERIFIED' in r and 'WARNING' in r)
r = recall('Nanite', 'default', 'import', 'fallback')
check('recall: Nanite import fact found', 'Nanite' in r and 'FACT/VERIFIED' in r)
c = subprocess.run([py, str(HERE / 'kb_check.py')], capture_output=True, text=True, encoding='utf-8')
check('kb_check passes on the inbox', c.returncode == 0)
print('ALL PASS' if ok else 'SOME FAILED')
sys.exit(0 if ok else 1)

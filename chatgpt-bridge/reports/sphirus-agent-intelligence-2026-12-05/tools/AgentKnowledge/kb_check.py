"""kb_check.py [file]  -- validate structured knowledge entries (below the marker in lessons-inbox.md).

Checks each structured line: known CATEGORY / STATUS, evidence for VERIFIED facts and solutions, a cause for FAILED entries,
no VERIFIED hypothesis, quoted words for PREFERENCE, a replacement for SUPERSEDED, and evidence paths that do not exist
(warning only: evidence may live outside the project). Exit 1 if any entry is invalid. Read-only."""
import re, sys, pathlib
try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")  # Windows consoles default to cp125x
except Exception:
    pass
from kb_common import ROOT, INBOX, MARKER, parse_line, validate


def main(argv):
    path = pathlib.Path(argv[0]) if argv else INBOX
    text = path.read_text(encoding='utf-8', errors='replace')
    if MARKER not in text:
        print('marker not found (%s) - no structured section yet' % MARKER); return 0
    body = text.split(MARKER, 1)[1].splitlines()
    start = text.split(MARKER, 1)[0].count('\n') + 2
    bad = n = warn = 0
    for k, ln in enumerate(body):
        s = ln.strip()
        if not s or s.startswith('#') or s.startswith('Format') or s.startswith('>') or s.startswith('-'):
            continue
        e = parse_line(s)
        lineno = start + k
        if e is None:
            if re.match(r'^\d{4}-\d{2}-\d{2} \|', s):
                print('L%d INVALID: not in the 8-field structured format' % lineno); bad += 1
            continue
        n += 1
        probs = validate(e)
        for pth in re.findall(r'(?:Docs|Tools|Saved|\.agents)/[\w./-]+', e['evidence']):
            if not (ROOT / pth.rstrip('.,;)')).exists():
                print('L%d warn: evidence path not found in project: %s' % (lineno, pth)); warn += 1
        if probs:
            bad += 1
            print('L%d INVALID: %s' % (lineno, '; '.join(probs)))
    print('kb_check: %d structured entries, %d invalid, %d warnings' % (n, bad, warn))
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))

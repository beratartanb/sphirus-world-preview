"""kb_add.py --agent A --cat CATEGORY --status STATUS --area AREA --what "statement" --evidence "path" --rule "rule / next step"
Append one validated structured entry to Docs/AgentKnowledge/lessons-inbox.md (creates the structured section marker once).
Refuses invalid entries (see kb_common.validate) and exact duplicates. Prints the appended line."""
import argparse, datetime, sys
try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")  # Windows consoles default to cp125x
except Exception:
    pass
from kb_common import INBOX, MARKER, CATEGORIES, STATUSES, parse_line, validate


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--agent', required=True)
    ap.add_argument('--cat', required=True, choices=CATEGORIES)
    ap.add_argument('--status', required=True, choices=STATUSES)
    ap.add_argument('--area', required=True)
    ap.add_argument('--what', required=True)
    ap.add_argument('--evidence', default='-')
    ap.add_argument('--rule', default='-')
    ap.add_argument('--date', default=datetime.date.today().isoformat())
    ap.add_argument('--dry-run', action='store_true')
    a = ap.parse_args()
    clean = lambda s: ' '.join(s.replace('|', '/').split())
    line = '%s | %s | %s | %s | %s | %s | %s | %s' % (a.date, clean(a.agent), a.cat, a.status, clean(a.area), clean(a.what), clean(a.evidence), clean(a.rule))
    e = parse_line(line)
    probs = validate(e) if e else ['could not parse']
    if probs:
        print('REFUSED:', '; '.join(probs)); return 1
    raw = INBOX.read_bytes().decode('utf-8')
    nl = '\r\n' if '\r\n' in raw else '\n'
    if line in raw:
        print('REFUSED: exact duplicate already present'); return 1
    add = ''
    if MARKER not in raw:
        add += nl + nl + MARKER + nl + 'Format: `YYYY-MM-DD | agent | CATEGORY | STATUS | area | statement | evidence | rule`' + nl
    add += (nl if not raw.endswith(('\n', '\r\n')) else '') + line + nl
    if a.dry_run:
        print('DRY RUN, would append:', line); return 0
    with open(INBOX, 'ab') as fh:
        fh.write(add.encode('utf-8'))
    print('appended:', line)
    return 0


if __name__ == '__main__':
    sys.exit(main())

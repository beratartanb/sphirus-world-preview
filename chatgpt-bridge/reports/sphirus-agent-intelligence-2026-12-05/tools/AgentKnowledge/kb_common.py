"""Shared helpers for the SPHIRUS knowledge tools (standard library only, Python 3.8+)."""
import pathlib, re

ROOT = pathlib.Path(__file__).resolve().parents[2]
INBOX = ROOT / 'Docs' / 'AgentKnowledge' / 'lessons-inbox.md'
MARKER = '## Structured entries (format 2026-12-05)'
CATEGORIES = ('FACT', 'SOLUTION', 'FAILED', 'HYPOTHESIS', 'PREFERENCE', 'REFERENCE', 'DECISION', 'SUPERSEDED')
STATUSES = ('VERIFIED', 'CANDIDATE', 'REJECTED', 'SUPERSEDED')
LINE = re.compile(r'^(\d{4}-\d{2}-\d{2}) \| ([^|]+) \| ([A-Z]+) \| ([A-Z]+)(?: -> [^|]+)? \| ([^|]+) \| (.+?) \| (.+?) \| (.+)$')
# stores searched by kb_recall: (glob relative to ROOT, kind)
STORES = [
    ('Docs/AgentKnowledge/*.md', 'knowledge'),
    ('Docs/AgentKnowledge/competence/*.md', 'competence'),
    ('Docs/Architecture/*.md', 'architecture'),
    ('Docs/Architecture/adr/*.md', 'adr'),
    ('Docs/AssetRegistry/open-issues.md', 'open-issue'),
    ('Docs/AssetRegistry/motion-acceptance.md', 'acceptance'),
    ('Docs/AssetRegistry/CHANGELOG.md', 'changelog'),
    ('Docs/AssetRegistry/capability-map.md', 'capability'),
    ('.agents/skills/*/references/*.md', 'skill-ref'),
]
FLAG_WORDS = ('FAILED', 'REJECTED', 'SUPERSEDED', 'REVERT', 'reverted', 'rejected', 'did not work', 'do not repeat', 'NOT promoted')


def parse_line(s):
    m = LINE.match(s.strip())
    if not m:
        return None
    d, agent, cat, status, area, stmt, ev, rule = (x.strip() for x in m.groups())
    return {'date': d, 'agent': agent, 'category': cat, 'status': status, 'area': area, 'statement': stmt, 'evidence': ev, 'rule': rule}


def validate(e):
    """Return a list of problems for one structured entry (empty list = valid)."""
    p = []
    if e['category'] not in CATEGORIES:
        p.append('unknown category %s' % e['category'])
    if e['status'] not in STATUSES:
        p.append('unknown status %s' % e['status'])
    ev = e['evidence'].lower()
    if e['category'] in ('FACT', 'SOLUTION') and e['status'] == 'VERIFIED' and ev in ('', '-', 'none', 'n/a'):
        p.append('VERIFIED %s needs an evidence path' % e['category'])
    if e['category'] == 'FAILED' and not re.search(r'\b(because|cause|why|due to|->|=)\b|:', e['statement'] + ' ' + e['rule'], re.I):
        p.append('FAILED entry must say why it failed')
    if e['category'] == 'FAILED' and e['status'] == 'VERIFIED' and re.search(r'\b(use|do|works?)\b', e['rule'], re.I) and 'not' not in e['rule'].lower() and 'instead' not in e['rule'].lower():
        p.append('FAILED entry rule reads like a positive instruction; state the cause and "do not repeat without ..." or name the replacement with "instead"')
    if e['category'] == 'HYPOTHESIS' and e['status'] == 'VERIFIED':
        p.append('a HYPOTHESIS cannot be VERIFIED; record the verified result as FACT/SOLUTION and mark the hypothesis SUPERSEDED')
    if e['category'] == 'PREFERENCE' and '"' not in e['statement'] and '“' not in e['statement']:
        p.append('PREFERENCE needs the user\'s words in quotes')
    if e['category'] == 'SUPERSEDED' and e['evidence'] in ('', '-'):
        p.append('SUPERSEDED needs the replacing entry/evidence')
    return p

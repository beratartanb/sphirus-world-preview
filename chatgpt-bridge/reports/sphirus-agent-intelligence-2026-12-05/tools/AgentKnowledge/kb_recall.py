"""kb_recall.py <keywords...> [--top N] [--kind knowledge,adr,...]  -- recall SPHIRUS project knowledge before acting.

Searches the shared stores (Docs/AgentKnowledge, Docs/Architecture, open issues, motion acceptance, CHANGELOG, capability map,
skill references) paragraph by paragraph, ranks with BM25 over the keywords, and prints file:line, kind, structured category /
status when the paragraph is a structured inbox entry, and a WARNING tag for failed / rejected / superseded knowledge.
Read-only; standard library only. Recalled text is evidence about a dated state, not certainty: re-check before acting."""
import math, re, sys
from collections import Counter
try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")  # Windows consoles default to cp125x
except Exception:
    pass
from kb_common import ROOT, STORES, FLAG_WORDS, parse_line

TOK = re.compile(r'[A-Za-z0-9_]+')


def toks(s):
    return [t.lower() for t in TOK.findall(s)]


def paragraphs(path):
    lines = path.read_text(encoding='utf-8', errors='replace').splitlines()
    buf, start = [], 1
    for i, ln in enumerate(lines + [''], start=1):
        structured = parse_line(ln) is not None
        if (not ln.strip() or structured or ln.startswith('#') or ln.startswith('|')) and buf:
            yield start, '\n'.join(buf)
            buf = []
        if structured or ln.startswith('|'):
            yield i, ln
            continue
        if ln.strip():
            if not buf:
                start = i
            buf.append(ln)


def main(argv):
    top, kinds, words = 12, None, []
    i = 0
    while i < len(argv):
        if argv[i] == '--top':
            top = int(argv[i + 1]); i += 2; continue
        if argv[i] == '--kind':
            kinds = set(argv[i + 1].split(',')); i += 2; continue
        words.append(argv[i]); i += 1
    if not words:
        print(__doc__); return 2
    q = [w for w in toks(' '.join(words))]
    docs = []
    for pattern, kind in STORES:
        if kinds and kind not in kinds:
            continue
        for p in sorted(ROOT.glob(pattern)):
            if p.name.endswith('.pre_20261203_jolt_meshopt'):
                continue
            for ln, text in paragraphs(p):
                t = toks(text)
                if t:
                    docs.append((p, ln, kind, text, Counter(t), len(t)))
    if not docs:
        print('no stores found under', ROOT); return 1
    n = len(docs); avg = sum(d[5] for d in docs) / n
    df = Counter()
    for d in docs:
        for w in set(q):
            if d[4][w]:
                df[w] += 1
    scored = []
    for d in docs:
        s = 0.0
        for w in q:
            f = d[4][w]
            if not f:
                continue
            idf = math.log(1 + (n - df[w] + 0.5) / (df[w] + 0.5))
            s += idf * f * 2.2 / (f + 1.2 * (0.25 + 0.75 * d[5] / avg))
        hit = sum(1 for w in set(q) if d[4][w])
        if s > 0:
            scored.append((s * (0.5 + hit / len(set(q))), d))
    scored.sort(key=lambda x: -x[0])
    print('kb_recall: %d paragraphs searched, %d matches, showing %d  (query: %s)' % (n, len(scored), min(top, len(scored)), ' '.join(q)))
    for s, (p, ln, kind, text, _, _) in scored[:top]:
        e = parse_line(text)
        tag = ''
        if e:
            tag = ' [%s/%s]' % (e['category'], e['status'])
        if (e and e['category'] in ('FAILED', 'SUPERSEDED')) or (e and e['status'] in ('REJECTED', 'SUPERSEDED')) or \
           (not e and any(w in text for w in FLAG_WORDS)):
            tag += ' WARNING: failed/rejected/superseded knowledge - do not repeat or rely on it without new evidence'
        rel = p.relative_to(ROOT).as_posix()
        snippet = ' '.join(text.split())
        print('\n%.2f  %s:%d  (%s)%s\n    %s' % (s, rel, ln, kind, tag, snippet[:420] + ('...' if len(snippet) > 420 else '')))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))

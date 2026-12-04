# ADR practice (adapted from mattpocock/skills domain-modeling ADR-FORMAT, MIT)

Write an ADR only when all three hold:
1. **Hard to reverse** - changing your mind later costs real work (asset formats, owner choice, plugin adoption, data layout used by many assets).
2. **Surprising without context** - a future agent would "fix" it back.
3. **A real trade-off** - there were genuine alternatives.

## File
`Docs/Architecture/adr/NNNN-slug.md` (next free number):
```
# NNNN Title
Status: ACCEPTED | SUPERSEDED by NNNN | REJECTED   Date: YYYY-MM-DD   Agent/user: ...
Context, decision and why in 1-4 sentences. Evidence: paths.
Considered options (only if worth remembering). Consequences (only if non-obvious).
```
Index in `Docs/Architecture/README.md`. A user decision is quoted with its date. Agents read the ADRs of the area before proposing a change there and do not re-argue an ACCEPTED ADR without new evidence (cite it).

## What qualifies here
Owner choices (single camera owner, contact plan as the only contact owner), adopting or refusing an engine/plugin path (Jolt research-only, CommonUI adoption when decided), data contracts many assets depend on (mask/ability data asset layout when designed), deliberate deviations from engine defaults, constraints invisible in assets (gated runner, no git, NoAI rules belong in AGENTS/CLAUDE, not ADRs).

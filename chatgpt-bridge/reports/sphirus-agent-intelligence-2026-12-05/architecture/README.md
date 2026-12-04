# SPHIRUS architecture records

Owner: `sphirus-system-architecture` (shared Claude + Codex skill). Agent-neutral.

- `adr/NNNN-*.md` - architecture decisions that are hard to reverse, surprising without context and the result of a real trade-off. Read the ADRs of an area before proposing a change there; do not re-argue an ACCEPTED one without new evidence.
- `GLOSSARY.md` - shared terms (no implementation detail).
- Current system map (dated, re-trace live): `.agents/skills/sphirus-system-architecture/references/system-map.md`.

| ADR | Title | Status |
|---|---|---|
| 0001 | Traversal contacts have one owner: the contact plan | ACCEPTED 2026-12-01 |
| 0002 | One gameplay camera owner: AC_Sph_Camera | ACCEPTED 2026-11-12 |
| 0003 | Jolt Physics stays a research tool; methods move to Chaos owners | ACCEPTED 2026-12-03 |
| 0004 | One canonical skill tree for Claude and Codex | ACCEPTED 2026-12-01 |
| 0005 | External agent skill packs are folded in as methods, not installed | ACCEPTED 2026-12-05 |

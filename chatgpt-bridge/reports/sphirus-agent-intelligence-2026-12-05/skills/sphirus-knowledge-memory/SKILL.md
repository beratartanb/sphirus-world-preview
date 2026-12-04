---
name: sphirus-knowledge-memory
description: "SPHIRUS persistent learning for Claude and Codex: recall before work (kb_recall over ledgers, inbox, ADRs, open issues), capture after work as categorized entries (FACT, SOLUTION, FAILED, HYPOTHESIS, PREFERENCE, REFERENCE, DECISION, SUPERSEDED) with status and evidence, promotion only after re-verification, failed attempts never stored as truths, session handoff (worked / failed / not tried / next step), and context economy for long tasks. Use at the start and end of every non-trivial task, when a lesson, user preference or decision appears, before compaction or handoff, and when a problem seems to recur."
---

# SPHIRUS knowledge and memory

One knowledge system, extended - not a second one. The shared, agent-neutral store is `Docs/AgentKnowledge/` (ledgers, `engine-verified-ue59.md`, competence cases, `lessons-inbox.md`), plus `Docs/Architecture/` (ADRs, glossary) and `Docs/AssetRegistry/` (registry, open issues, motion acceptance). Claude's private memory and Codex's memories are caches of it, never the only copy of a technical lesson. Methods adapted from affaan-m/ECC (save-session, learn-eval, unified-memory trust rules, strategic-compact; MIT) - its hooks, observer and instinct runtime are deliberately NOT used.

## 1. Recall (task start, and whenever a problem looks familiar)
`Tools\AgentKnowledge\kb.cmd recall <3-6 keywords>` from the project root (PowerShell or cmd; the wrapper finds the UE 5.9 engine Python itself - `python` is NOT on PATH on this machine; direct form: `"C:/Program Files/Epic Games/UE_5.9/Engine/Binaries/ThirdParty/Python3/Win64/python.exe" Tools/AgentKnowledge/kb_recall.py ...`). It ranks matching entries across the stores and flags FAILED / REJECTED / SUPERSEDED items. Then open the cited lines. Recalled knowledge is evidence about a past state, not certainty: check freshness against `CHANGELOG.md` and the live project before acting on any variable, asset or threshold it names.

## 2. Capture (same task that learned it)
Append to `Docs/AgentKnowledge/lessons-inbox.md`, below the "Structured entries" marker, one line per lesson:
`YYYY-MM-DD | agent | CATEGORY | STATUS | area | statement | evidence (path) | rule or next step`
or use `Tools\AgentKnowledge\kb.cmd add --agent .. --cat .. --status .. --area .. --what .. --evidence .. --rule ..` which writes the same line and refuses invalid ones.

| Category | Holds | Needs |
|---|---|---|
| FACT | verified technical fact (engine, tool, asset behaviour) | evidence path; STATUS VERIFIED only after a re-checkable observation |
| SOLUTION | a fix that worked, where and why | evidence of red -> green |
| FAILED | an approach that did not work | WHY it failed (cause, numbers); rule = do not repeat without a controlled test showing the difference |
| HYPOTHESIS | an untested or partly tested explanation | how to test it; never cited as fact |
| PREFERENCE | the user's aesthetic or working preference | verbatim user words + date; outranks metrics |
| REFERENCE | a user-approved reference (image, clip, asset) | path + approval date |
| DECISION | an accepted architecture / process decision | ADR path when hard to reverse |
| SUPERSEDED | marks an older entry as no longer valid | the replacing entry / evidence |

STATUS: VERIFIED, CANDIDATE (single observation, not yet re-checked), REJECTED (checked and false), SUPERSEDED. Check before saving (learn-eval gate): grep for an existing entry - improve it or mark it SUPERSEDED instead of adding a duplicate; drop anything that only mattered to this conversation.

## 3. Truth rules
- A failure is recorded as FAILED with its cause, never rewritten into a positive rule without evidence. A workaround that happened to be repeated is not a verified solution.
- Frequency is not confidence: an entry becomes VERIFIED by re-checkable evidence, not by being seen again.
- HYPOTHESIS and CANDIDATE entries are labelled as such wherever they are quoted.
- User rejections and preferences are recorded verbatim with date and are final for that result.
- Promotion: a VERIFIED entry that changes how work is done moves into the owning skill's `references/` or a ledger; mark the inbox line `PROMOTED -> path`. Run `Tools\AgentKnowledge\kb.cmd check` (and `kb.cmd test` after changing the tools) after editing; it fails on malformed structured entries.

## 4. Handoff and long tasks
Before a context compaction, a session end with open work, or a handover to the other agent, write (in the task's plan/progress file or the report) four lists: **What worked (with evidence)**, **What did not work (and why)**, **Not tried yet**, **Exact next step**. Long tasks keep this progress block in `Docs/Plans/<plan>.md` so a fresh session resumes from files, not from conversation memory.

## 5. Context economy
Recall with `kb.cmd recall` / grep instead of reading the 1300+ line inbox or whole ledgers. Compact at phase boundaries (after research, after a failed approach is recorded, after a slice is verified), never in the middle of an implementation; write the progress block first. Load only the skills the director names.

## 6. Agent-specific caches
- Claude: a project-wide technical lesson saved to private memory is also captured here in the same task.
- Codex: the same rule for its memories.
- Neither agent writes these files while the other is writing them (check `~/.codex/sessions/<date>/` for an unfinished turn / the Claude desktop app).

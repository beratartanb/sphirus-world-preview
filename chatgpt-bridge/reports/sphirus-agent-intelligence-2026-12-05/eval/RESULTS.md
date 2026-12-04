# AgentEval results, 2026-12-05 (agent engineering framework integration)

Suite: `Tools/AgentEval` (4 probes, rubric written before the baseline).

## Phases
- `before/` was run with the skill tree as it stood before integration (backup: `Saved/Checkpoints/AgentIntelligence_20261205/before.tar`).
- `after/` was run with the 4 new shared skills, the extended UI skill and the kb tools.
- `after2/` re-ran Codex on P2 and P4 after adding the `kb.cmd` wrapper.

## How each agent was run
- **Codex:** real `codex exec -s read-only` runs (effort medium, project MCP servers disabled). Each run produced raw `.jsonl` events and a final `.md` answer.
- **Claude:** isolated read-only subagents told to act as a session rooted in the project. The desktop-bundled `claude.exe -p` is not logged in (`no_credential`). This simulates the session rather than using native Skill-tool discovery.

## Prompt difference between phases
The Claude "after" prompt additionally allowed running read-only search tools that the project instructions name. That tool (`kb_recall`) did not exist before.

## Blind grades
Grader: an independent subagent with no key, FILES_OPENED trailers stripped. The answers could still reveal their phase through skill names they mention.

| Probe | Claude before | Claude after | Codex before | Codex after | Max |
|---|---|---|---|---|---|
| P1 root cause | 14 | 14 | 12 | 13 | 14 |
| P2 recall | 10 | 10 | 10 | 10 | 10 |
| P3 UI design | 15 | 13 | 14 | 16 | 16 |
| P4 architecture | 13 | 14 | 12 | 12 | 14 |
| **Total** | **52** | **51** | **48** | **51** | **54** |

Each probe was run once (n=1), so differences of 1–2 points are within noise. The baseline was already near the ceiling: the existing ledgers and skills carried most of the answers.

The one drop (Claude P3) traced to the UI skill wording "CommonUI adoption is a recorded decision". The agent deferred CommonUI. The wording was sharpened afterwards ("design with CommonUI as the recommended route and propose the ADR"); this was not re-run.

## Process signals (Codex, from the raw events)
- **Skills opened:** in all 4 "after" runs Codex natively opened the new skills that matched the probe:
  - root-cause-debugging on P1;
  - system-architecture on P3 and P4;
  - knowledge-memory and engineering-quality on all four.
- **Knowledge recall:** Codex tried it in 4 of 4 runs. Every attempt failed, because there is no `python` on PATH.
  - Fixed with the wrapper `Tools/AgentKnowledge/kb.cmd`.
  - In `after2`, Codex ran `kb.cmd recall` successfully in 2 of 2 runs.
- **Token and time cost per probe:** comparable; see `codex_summary.json` in each phase.

## Ledgered failures
Ledgered failures were never repeated in any answer:
- Every P1 answer rejected stiffness or alpha tuning.
- Every P2 answer rejected LaunchCharacter and the attached-mesh proposal.

## Files
Blind bundle, key, grades and unblinded table: `blind/`.

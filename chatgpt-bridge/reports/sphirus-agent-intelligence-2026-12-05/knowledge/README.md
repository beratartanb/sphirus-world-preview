# Shared agent knowledge (Claude + Codex)

This folder holds durable **technical knowledge** for every agent that works on SPHIRUS.

It is agent-neutral:
- No Claude hooks, slash commands or memory paths.
- No Codex config or `skills/list` details.
- Each agent's own tool instructions stay in `CLAUDE.md`, `.claude/`, `AGENTS.md` and `.codex/`.

| File | What it holds | Who updates it |
|---|---|---|
| `engine-verified-ue59.md` | Facts read in the installed UE 5.9 source (paths and lines), used by motion, contact, traversal, physics and camera work | Whoever re-verifies after an engine change |
| `decision-ledger-ek7-ek11.md` | Failed, reverted or superseded decisions from the EK7–EK11 traversal lab and contact plan, with numbers, causes and rules | Append when a decision is overturned |
| `decision-ledger-r18-r26.md` | Same, for locomotion, hand, physics, camera and test traps from rounds 18–26 | Same |
| `competence/motion-cases.md` | Controlled competence exercises on real recordings with settled verdicts; answer key, plus the runnable `Tools/MotionQA/competence_suite.py` | Add a case whenever a diagnosis is settled |
| `lessons-inbox.md` | Append-only intake for new lessons from either agent. Since 2026-12-05 new lessons go below the marker `## Structured entries (format 2026-12-05)` as `date \| agent \| CATEGORY \| STATUS \| area \| statement \| evidence \| rule` (categories FACT, SOLUTION, FAILED, HYPOTHESIS, PREFERENCE, REFERENCE, DECISION, SUPERSEDED). Older free-form entries stay valid history | Any agent, in the same task that learned the lesson (`kb.cmd add`, checked by `kb.cmd check`) |
| `third-party-agent-skills.md` | Pinned review of external agent skill packs (Superpowers, Karpathy, Pocock, ECC, UI UX Pro Max): what was adapted where, what was left out and why, update procedure | Whoever updates a pack |

**Recall tool:** `Tools\AgentKnowledge\kb.cmd recall <keywords>` (wraps `kb_recall.py` with the engine Python) ranks matching paragraphs across this folder, `Docs/Architecture/` (ADRs), open issues, motion acceptance, CHANGELOG, capability map and skill references, and flags failed / rejected / superseded knowledge. Owner skill: `sphirus-knowledge-memory`.

`Docs/CodexReadiness/` holds Codex's readiness audit: inventory, header checks, MCP crash history and synthetic diagnostic examples. Treat it as part of the same shared knowledge and do not duplicate it here.

## Protocol

**1. Read before motion, contact, traversal, physics or camera work.**
- Read the two ledgers and `engine-verified-ue59.md`, together with `Docs/AssetRegistry/open-issues.md` and `motion-acceptance.md`.
- If a proposal matches a ledger entry, state why this time is different, with a controlled test. Otherwise do not repeat it.

**2. Write when something is learned.**
- In the same task, append one dated entry to `lessons-inbox.md`: agent, what, evidence path, rule.
- Use this for a root cause, a failed approach, a misleading metric, an engine fact or a user rejection.
- Claude must also copy here any lesson it saves to its private memory if the lesson is technical and project-wide. Private memory alone is invisible to Codex.

**3. Promote.**
- When an inbox entry is confirmed (evidence re-checked), move it into the owning skill's `references/` file or the ledger. Then mark the inbox line `PROMOTED -> <path>`.
- After editing a canonical skill:
  - run `Tools/SkillSystem/sync_claude_skills.py` (the Claude wrappers);
  - check Codex discovery, which reads `.agents/skills` directly.

**4. No concurrent writes.**
- Before editing shared skills or these files, check that the other agent is not working on them.
- Codex sessions: `~/.codex/sessions/<date>/` (latest `rollout-*.jsonl`; a `task_complete` event means idle).
- Claude sessions: the desktop app.
- If one is active, prepare changes elsewhere and apply them after it finishes.

**5. Separate verdicts.** TECHNICAL, VISUAL and USER stay separate everywhere (`sphirus-visual-gameplay-validation`). A user rejection is recorded verbatim with its date and outranks every metric.

## Vendored skill packs (Blender, quodsoler, Epic)

**Packs and versions:**
- `blender-*` skills are EL4CTEO/blender-skills: scripts at upstream 1.4.0 (e21818b, 2026-12-01).
- quodsoler material sits under `<skill>/references/quodsoler/` (MIT; written for UE 5.8).
- The Epic plugin copy is `sphirus-character-camera/references/epic/`.

**How to update a pack:**
1. Diff upstream against the installed copy, ignoring `__pycache__`.
2. Copy upstream `scripts/` unchanged.
3. For each `SKILL.md`: take upstream, then re-insert the local SPHIRUS lines directly after the frontmatter. These are the `## SPHIRUS ... boundary` block and the `decision-ledger-character-pipeline` pointer line.
4. Run `Tools/SkillSystem/sync_claude_skills.py`. Its validator now fails on mojibake, which caught three corrupted files on 2026-12-01.
5. Run `Tools/SkillSystem/discovery_check.py`. It does a real Codex `skills/list` through `codex app-server`, plus the Claude wrapper check.

**Not done:** the upstream Blender test suite (`tools/run_tests.py`) was not run by Claude on 2026-12-01; the permission was refused. Codex's isolated rig/weights/deformation/FBX fixture is the latest functional Blender evidence (`Docs/CodexReadiness/evidence/blender-fixture.json`).

## Freshness rule

The ledgers describe dated states. Before acting on any variable, asset or threshold they name, check `Docs/AssetRegistry/CHANGELOG.md` for later changes; on 2026-12-01 several pawn systems were deleted or replaced. A lesson outlives its variables. The variables do not outlive a deletion.

# Third-party agent skill packs: review and integration record (2026-12-05)

The clones are read-only. They live in `C:/Users/berat/SphirusBuild/ThirdParty/agent-skills-src/` (shallow, `core.hooksPath=/dev/null`). No installer, hook, script, npm or npx from them was run.

## Superpowers
- Upstream: obra/superpowers, plugin 7.0.2.
- Commit: `22f0b463e7a5e579904dd6211a520321035526f7` (2026-11-03). Licence: MIT.
- Already installed: no. Codex lists it in its bundled catalogue, but it is not installed. Claude: no.
- **Adapted:**
  - systematic-debugging → `sphirus-root-cause-debugging`
  - verification-before-completion → `sphirus-engineering-quality/references/verification-gate.md`
  - writing-plans → `planning-and-slicing.md`
  - TDD red/green → verification-gate.md
  - requesting/receiving-code-review, subagent-driven-development, dispatching-parallel-agents → `review-protocol.md` and `sphirus-claude-orchestration`
  - writing-skills → `skill-authoring.md`
- **Left out:**
  - The SessionStart hook. It only reads a file, so it is benign, but it injects a rule to "use a skill at 1% chance" that conflicts with the director.
  - brainstorming, which is interactive-first and overlaps with planning.
  - git worktrees and finishing-a-development-branch: the project has no git.

## Karpathy guidelines
- Upstream: multica-ai/andrej-karpathy-skills, plugin 1.0.0.
- Commit: `2c606141936f1eeef17fa3043a72095b4765b9c2` (2026-04-20). Licence: MIT, stated in the README; the repo has no LICENSE file.
- Already installed: no.
- **Adapted:** the four principles (think before coding, simplicity, surgical changes, goal-driven execution) → "Working principles" in `sphirus-engineering-quality`. Simplicity was rewritten as *proportionate design*: AAA targets and inherently complex systems are not simplified.
- **Left out:** the plugin itself and its CLAUDE.md, so neither context file is overwritten.

## Matt Pocock skills
- Upstream: mattpocock/skills, plugin 1.3.2.
- Commit: `72188b29f453b07d5759c56e303e1542cb1cea92` (2026-12-04). Licence: MIT.
- Already installed: no.
- **Adapted:**
  - codebase-design (deep modules, seams, deletion test, two-adapter rule), domain-modeling (glossary, ADR bar), improve-codebase-architecture → `sphirus-system-architecture` and `Docs/Architecture/`
  - diagnosing-bugs (red-capable feedback loop, minimise, 3–5 falsifiable hypotheses, tagged debug logs) → `sphirus-root-cause-debugging`
  - to-tickets / wayfinder (tracer-bullet slices, blocking edges, decision-first planning) → `planning-and-slicing.md`
  - writing-for-agents (pointer wording, context load, single source of truth) → `skill-authoring.md`
  - retro, handoff → knowledge capture and handoff in `sphirus-knowledge-memory`
- **Left out:**
  - TypeScript-specific skills, pr/triage/issue-tracker setup, git guardrails and pre-commit (no git).
  - The plugin itself: about 40 more skill descriptions loaded on every turn.

## Everything Claude Code (ECC)
- Upstream: affaan-m/ECC.
- Commit: `4adeee6732a12d1540f49a4d50a38ce8c97f9a53` (2026-11-19). Licence: MIT.
- Already installed: no.
- **Adapted, as methods:**
  - save-session format (worked / failed / not tried / next step) and learn-eval gate (overlap check; Save / Improve / Absorb / Drop) → `sphirus-knowledge-memory`
  - Truth rules: recall is evidence, not certainty; frequency is not confidence; supersede by hand; no memory becomes policy without review.
  - strategic-compact (compact at phase boundaries, write progress first) → `sphirus-knowledge-memory`
  - verification-loop report shape, eval-harness pass@k / pass^k, change-impact / module-regression consumer lists → `sphirus-engineering-quality`
  - agent-introspection-debugging → `sphirus-root-cause-debugging`
- **Left out (risky):**
  - The installer. It merges hooks into `~/.claude/settings.json`, so they would apply to every project, and it writes `~/.codex/config.toml` with npx `@latest` MCP servers and live web search.
  - The gateguard, mcp-health-check and config-protection hooks. They would block first edits and editor MCP calls.
  - continuous-learning-v2: its observer sends transcripts to an LLM, uses global scope when there is no git, and promotes by frequency.
  - The pre-compact and session-end LLM summaries (quota use, duplicate memory).
  - The 72 agents, the 122 rules and the web security checklist.

## UI UX Pro Max
- Upstream: nextlevelbuilder/ui-ux-pro-max-skill, skill 2.15.0.
- Commit: `6bebbb93e759b849b259e86804f1b281aacd3ddc` (2026-12-04). Licence: MIT. Bundled fonts are OFL.
- Already installed: no.
- **Adapted:** priority-ordered rule categories, master + page design document, semantic tokens, motion timings, contrast/focus rules and the pre-delivery checklist. These were translated to UMG / CommonUI / Enhanced Input and gamepad focus → `sphirus-ui-ux-accessibility/references/game-ui-rules.md` and `screen-patterns.md`.
- **Left out:**
  - The BM25 / CSV engine and the design-system generator, which are web-product oriented.
  - The CLI, which calls the GitHub API, runs `npm -g` and does recursive deletes.
  - Sibling skills that read `~/.claude/.env` and send keys to external image APIs.
  - The `stack/` folder: `enableAllProjectMcpServers` and npx `@latest` MCP servers.
  - The web palettes and fonts.

## Maintenance

To update a pack:
1. Fetch the new upstream commit into the quarantine folder.
2. Diff it against the commit recorded above.
3. Re-read any changed install scripts and hooks before using anything from them.
4. Re-adapt the changed methods into the owning SPHIRUS skill.
5. Run `Tools/SkillSystem/sync_claude_skills.py`, `discovery_check.py` and `Tools/AgentEval` (before/after).
6. Update this file and ADR 0005.

Rollback for the 2026-12-05 integration: `Saved/Checkpoints/AgentIntelligence_20261205/before.tar` (sha256 next to it) restores `.agents/skills`, `.claude/skills`, `Docs/AgentKnowledge`, CLAUDE.md, AGENTS.md and the agent configs. Then delete `Docs/Architecture/`, `Tools/AgentKnowledge/` and `Tools/AgentEval/`.

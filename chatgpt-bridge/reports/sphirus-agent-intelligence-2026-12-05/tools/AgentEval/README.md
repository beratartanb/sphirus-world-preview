# Tools/AgentEval - agent capability probes (Claude + Codex)

A read-only regression suite for the agents themselves: run the same probes before and after any change to skills, context files or knowledge, and grade the answers blind against a rubric that was written before any result was seen.

| File | What |
|---|---|
| `probes.json` | 4 probes: P1 root cause of a visible-foot slide; P2 recall of physics lessons (LaunchCharacter, attached simulated mesh); P3 game UI design (mask selection); P4 cross-system architecture (mask -> style, camera, traversal) |
| `rubric.md` | 0/1/2 criteria per probe (written 2026-12-05, before the baseline) |
| `run_codex_probes.py <phase>` | Real Codex runs: `codex exec -s read-only`, project MCP servers disabled, effort medium; writes `Saved/AgentEval/<phase>/codex_*` |

Claude side: the desktop-bundled `claude.exe -p` is not logged in on this machine (`api_error: no_credential`), so Claude probes run as isolated read-only subagents that are told to act as a session rooted in this project (read CLAUDE.md, list `.claude/skills`, open skills as a session would). That is a simulation of native discovery, not the native Skill tool; native discovery is covered by `Tools/SkillSystem/discovery_check.py`. Once the CLI is logged in (`claude` → `/login` by the user), Claude probes can run natively with `claude -p ... --strict-mcp-config --mcp-config "{\"mcpServers\":{}}" --allowedTools "Read Grep Glob Skill"`.

Grading: an independent reviewer gets the two answers of one agent for one probe in random order (A/B), the rubric, and no phase labels; scores are averaged per probe. Answers can still reveal their phase through skill names; say so in the report.

Results of runs: `Saved/AgentEval/<phase>/` and `Saved/AgentEval/README.md`.

# 0004 One canonical skill tree for Claude and Codex
Status: ACCEPTED   Date: 2026-12-01   Recorded by: Claude (from Codex Technical Readiness report)

Shared expertise lives once in `.agents/skills/<name>/` (read natively by Codex); Claude gets generated wrappers in `.claude/skills/` (`Tools/SkillSystem/sync_claude_skills.py`). Only agent-specific workflows (e.g. `sphirus-claude-orchestration`) live outside the canonical tree. Technical knowledge is agent-neutral in `Docs/AgentKnowledge/`. Evidence: `Docs/CodexReadiness/README.md`, `Tools/SkillSystem/discovery_check.py`.

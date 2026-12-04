---
name: sphirus-engineering-quality
description: "SPHIRUS Engineering Quality Framework - the working standard for every non-trivial SPHIRUS change or diagnosis: understand goal and current state, recall ledgers, owned capability, success criteria before work, controlled plan, surgical change, evidence-gated verification (technical / runtime / visual / gameplay / user verdicts kept apart), regression, record lessons. Use when planning, implementing, reviewing or declaring done on any multi-step task; pairs with sphirus-game-dev-director (routing) and sphirus-root-cause-debugging (defects)."
---

# SPHIRUS Engineering Quality Framework

The director skill says WHO owns a change. This skill says HOW any non-trivial change is carried out and when it may be called done. It holds for Claude and Codex alike. Trivial edits (a typo, a one-line doc fix) use judgment, not the full loop.

## The loop (14 steps, each ends on a checkable result)
1. **Goal and state.** Restate the user's goal in one sentence and read the live state (editor > saved packages > dated evidence > docs). Done when the goal and the current owner are written in the task notes, with freshness.
2. **Recall.** Run `Tools\AgentKnowledge\kb.cmd recall <keywords>` and read the matching ledger / inbox / ADR entries (`sphirus-knowledge-memory`). Done when every ledgered failure that matches the plan is named, or "none found" is stated.
3. **Owned capability.** capability-map + `registry.json`: the five registry questions (own it? quality? extend? best candidate? custom really needed?).
4. **Skills.** Load the owner skill and only the consulted skills the director names.
5. **Root cause** (defects): `sphirus-root-cause-debugging`. Done when the first wrong stage is named with evidence.
6. **Success criteria.** Measurable, written BEFORE implementation, one row per verdict type (below). Weak criteria ("make it feel better") are sharpened into observable checks first.
7. **Plan.** [references/planning-and-slicing.md](references/planning-and-slicing.md): files/assets touched, owner per file, vertical slices, blocking edges, the check that proves each slice, rollback.
8. **Implement surgically.** Every changed line, node or property traces to the goal. Match existing style; leave adjacent systems as they are; remove only what YOUR change orphaned. One mutating owner per asset (`sphirus-safe-unreal-iteration`).
9. **Technical verification.** Fresh evidence for each claim: [references/verification-gate.md](references/verification-gate.md).
10. **Runtime / gameplay test.** PIE or standalone with the real input path; achieved FPS recorded.
11. **Visual / reference check.** Look at the frames at full speed (`sphirus-visual-gameplay-validation`, `sphirus-aaa-environment-polish`, `sphirus-reference-review`).
12. **Regression.** The consumers of every shared owner you touched (see `sphirus-system-architecture` for the consumer list) re-checked; BEFORE/AFTER under identical protocol.
13. **Iterate.** A failed criterion sends you back to step 5, not to a parameter. After three failed fixes on one defect, stop and question the architecture (record why).
14. **Record.** Lessons, failed methods with reasons, decisions: `sphirus-knowledge-memory` capture step; ADR when the decision is hard to reverse (`sphirus-system-architecture`). Report with the contract below.

## Working principles (balance, not minimalism)
- **Think before acting.** State assumptions; when two readings exist, name both and choose with a reason (ask only when the choice is the user's).
- **Proportionate design.** As simple as the problem allows and as rich as the problem demands. A light switch stays simple; balance, contact, camera direction and cloth are genuinely complex and get the full physical model they need. Speculative options, unrequested configurability and abstractions with one user are cut; AAA quality targets are never cut to save effort.
- **Surgical change.** The diff contains the goal and nothing else. Unrelated defects you notice are reported, not fixed in passing.
- **Goal-driven loop.** "Fix it" becomes "this check goes red now and green after"; loop until the check passes, then look at the result.
- **Self-critique.** Before reporting, review your own diff/result as a hostile reviewer would ([references/review-protocol.md](references/review-protocol.md)).

## Verdicts are separate
| Verdict | Means | Never implied by |
|---|---|---|
| TECHNICAL | compiles, runs, no errors, references intact, metric thresholds met | — |
| RUNTIME / GAMEPLAY | real input path, control returns, no lock-ups, FPS achieved | compile/save success |
| VISUAL | frames inspected at full speed against reference | a better number |
| USER | the user accepted it | any agent verdict |
Labels: PASS / FAIL / PARTIAL / REVIEW_REQUIRED / NOT_TESTED. A compiling motion system is not realistic motion; a scene full of good assets is not AAA atmosphere.

## Red flags (stop and return to the loop)
"Should work now" - tuning a value until a symptom disappears - a fix bundled with clean-ups - a claim based on an agent's report without reading the diff/evidence - success declared from one still - the third fix attempt on the same defect.

## Report contract
Goal - owner(s) - recalled knowledge used - success criteria - what changed (paths) - evidence per verdict type with label - regressions checked - NOT_TESTED list - rollback - lessons recorded (paths).

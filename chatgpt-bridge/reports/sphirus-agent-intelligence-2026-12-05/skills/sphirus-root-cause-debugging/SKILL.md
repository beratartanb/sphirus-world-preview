---
name: sphirus-root-cause-debugging
description: "Root-cause discipline for any SPHIRUS defect (animation slide/pop/dip, retarget or contact error, physics/ragdoll, camera jump, Blueprint/C++ bug, performance regression, tool failure): build a red-capable feedback loop first, find the FIRST pipeline stage where the result goes wrong, rank falsifiable hypotheses, change one variable, fix at the owning stage, prove red->green, and stop after three failed fixes to question the architecture. Use before proposing any fix; never tune a parameter to hide a symptom."
---

# SPHIRUS root-cause debugging

Adapted from obra/superpowers `systematic-debugging` and mattpocock/skills `diagnosing-bugs` (MIT). Mechanics of Blueprint/C++ failures (logs, call stacks, lifecycle) stay in `ue-blueprint-cpp-debugging`; motion-specific measurement lives in the owner skills named in the stage table. This skill is the order of work.

## Iron rule
No fix before the first wrong stage is named with evidence. A value changed until the symptom disappears is a hidden defect, not a fix.

## 1. Recall before investigating
`Tools\AgentKnowledge\kb.cmd recall <symptom words>` plus the ledgers. If the symptom matches a ledgered root cause or a failed method, start from that record; repeating a ledgered failure requires a controlled test showing why this case differs.

## 2. Build the feedback loop (the main work)
One command or harness, already run once, that is:
- **red-capable**: it measures the user's exact symptom on the object the user sees (visible body, final camera, built game), so it can fail on this defect and pass once fixed;
- **deterministic** (or a pinned repro rate for timing bugs: loop the trigger, report n/N);
- **fast** and agent-runnable (human-in-the-loop only as a scripted, timestamped step).
Unreal loop options, best first: [references/ue-feedback-loops.md](references/ue-feedback-loops.md). If no loop can be built, say so, list what was tried, and ask for the missing access or artefact; do not move on to guessing.

## 3. Reproduce and minimise
Confirm the loop shows the reported failure (not a nearby one), then cut map, inputs, speed, direction and systems one at a time until every remaining element is needed for the failure. The minimal case becomes the regression check.

## 4. Find the first wrong stage
Walk the pipeline from source to screen and stop at the FIRST stage whose output is already wrong; later stages only carry the error. Motion / camera stage order and the per-stage measurement: [references/first-wrong-stage.md](references/first-wrong-stage.md). Compare against a working neighbour (same clip mirrored, the other foot, walk vs jog, previous build) and list every difference.

## 5. Hypotheses
3-5 ranked hypotheses, each falsifiable: "if X is the cause, changing Y removes the symptom and changing Z makes it worse". Test the cheapest discriminating one first; one variable per run. Tag temporary prints/telemetry with a unique prefix (`[DBG-<id>]`) and remove them at the end.

## 6. Fix at the owner, prove red -> green
Fix the stage that first went wrong, through its owner (`sphirus-game-dev-director` ownership; contact plan for traversal contacts; `AC_Sph_Camera` for camera). Run the loop: red before, green after; then the un-minimised original scenario; then the regression rows (`sphirus-engineering-quality` step 12). Then look at the frames at full speed: a green metric with a visibly wrong body is still a FAIL.

## 7. Three failed fixes
If three fixes for one defect have failed, or each fix moves the error elsewhere, stop fixing. Record the attempts (what, evidence, why it failed) as FAILED METHOD entries and question the design of the owner itself (`sphirus-system-architecture`). Discuss with the user before a fourth attempt.

## Red flags
"Probably X, let me change it" - several changes in one run - a metric relative to the driver instead of the world/visible result - a fix in the convenient object instead of the owner - success from a fixed-step run claimed for real-time play - stiffness, alpha, damping or interpolation raised to remove a slide/pop/jitter without a found cause.

## Output
Symptom (exact) - loop command + red evidence - minimal repro - first wrong stage + evidence - hypotheses tested (result each) - fix location (owner) - red->green evidence - regression rows - visual check - FAILED METHODS recorded - NOT_TESTED.

# Verification gate (adapted from obra/superpowers verification-before-completion, MIT, @22f0b46)

**Rule:** no status claim without fresh evidence produced in this task. Before writing "works", "fixed", "passes", "done" or any synonym:
1. IDENTIFY the check that proves the claim (table below).
2. RUN it completely, now (not an earlier run, not a subagent's word).
3. READ the full output: exit code, error count, warnings, the actual frames.
4. COMPARE with the success criterion written in step 6 of the loop.
5. CLAIM exactly what the evidence shows, with its path. Otherwise state the real status.

## Evidence per claim type (Unreal)
| Claim | Required evidence | Not sufficient |
|---|---|---|
| Blueprint compiles | compile with 0 errors read back from the Blueprint / log, after the last edit | "the node was added" |
| C++ builds | UBT exit 0 with the log tail read | IntelliSense clean, a previous build |
| Asset saved correctly | gated-runner save log + reload / readback of the changed property | MCP call returned true |
| Runtime behaviour | PIE/standalone run with the real input path, log + telemetry for the exact scenario | editor preview, construction script |
| Motion is fixed | world-space metric for the reported symptom on the VISIBLE body + full-speed look at the frames, same camera/session protocol as BEFORE | driver-relative metric, sparse stills, start/end pose only |
| Camera behaviour | the scenario in PIE with real/injected input, camera writers logged, frames seen | camera values in the details panel |
| No regression | each consumer of the touched owner re-run under the matched protocol | "nothing else references it" without a referencer query |
| Performance | achieved frame/GPU/game time over a stated window, capture overhead noted | requested frame cap, a single frame |
| Asset import | readback of LODs/triangles/collision/material slots (Nanite flag set explicitly) | import task returned without exception |
| Subagent / other agent finished | its diff or evidence read and checked | its success report |
| Requirement met | each requirement line checked against evidence | "tests pass" |

## Regression test discipline (red-green)
A check that never failed proves nothing. When a check guards a fix: run it on the broken state (RED), apply the fix (GREEN), and where cheap, revert the fix once to see it go red again. In Unreal the seam can be: an Automation / Functional test, a PIE harness script with telemetry thresholds, an offline metric (`Tools/MotionQA/`, `competence_suite.py`), or a capture-and-measure script. If no correct seam exists for the bug, say so; that absence is a finding for `sphirus-system-architecture`.

## Non-deterministic checks (PIE, physics, frame timing)
Repeat the scenario (k runs). Report pass@k (at least one pass) and pass^k (all pass) separately; acceptance uses pass^k. Fixed-step runs show logic; real-time runs show the player's experience; label which one you ran.

## Report shape
```
CHECK            STATUS        EVIDENCE
compile          PASS          Saved/Logs/...:L120 (0 errors)
pie_turn180_x5   PARTIAL 4/5   Saved/AgentEval/... (run 3: 11 cm slide)
visual           NOT_TESTED    full-speed video not reviewed
user             NOT_TESTED
NEXT PERMITTED STEP: ...
```

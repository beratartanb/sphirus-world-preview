# Review protocol (adapted from obra/superpowers requesting/receiving-code-review and subagent-driven-development, MIT)

## Self-review before reporting
Read your own diff / changed properties / captured frames as a reviewer with no stake in them:
- Does every change trace to the goal? Anything bundled?
- Which consumer of the touched owner could break, and was it re-run?
- Is any claim stronger than its evidence?
- Did a parameter hide a symptom whose cause is upstream?

## Independent review (high-risk changes)
Use an independent reviewer (subagent, the other agent, or a fresh session) when the change touches a shared owner (pawn, ABP, camera, contact plan, save) or the defect resisted two fixes. Give the reviewer the change and the success criteria, not your conclusion, so the review is not anchored. The reviewer is read-only.

## Receiving review (from the user, the other agent or a reviewer)
1. Read all of it before reacting. 2. Restate each point technically. 3. Verify against the project (is it true here? does a ledger say otherwise?). 4. Then accept with evidence, push back with evidence, or ask. No performative agreement and no blind implementation; a reviewer can be wrong about this project. A user rejection of a visual or feel result is final for that result and is recorded verbatim.

## Implementer / reviewer loop for delegated slices
For each slice: one implementer (sole writer of its files) -> report -> reviewer checks against the slice's criteria -> fixes by the implementer -> lead reads the evidence itself before marking the slice done. Parallel agents are read-only unless they own disjoint files; editor/asset mutation is always one writer (`sphirus-safe-unreal-iteration`).

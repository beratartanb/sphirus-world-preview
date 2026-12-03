# SPHIRUS — V358 contact-phase checkpoint

2026-12-03, UE5.9 CL60738873, active `sphirus_UE59`. **all six phases are OPEN**. This follows [V353's physical reactions and Enviro checkpoint](GAMEPLAY-PROGRESS-CHECKPOINT-V353.md). The tested physical-response gains and production hashes are preserved.

The source mantle does not release both hands together. Native-rate V354 samples show the original left middle-finger landmark remains near its initial support plane through approximately 1.4 s, while the right hand relocates around .4–.8 s and 1.1–1.4 s. The source also includes left-hand sliding and palm roll. These are contact hypotheses grounded in source trajectories, not automatic proof of load-bearing contact.

V355 adds default-OFF per-hand factors to isolated `AC_RehabLedge`. Existing `BP_RehabLedge` final hand application uses them for left/right positional and palm weights. It does not add an IK solver or movement owner. Backed-up packages: that component, the test pawn and its dependent `BP_RehabCameraPawn`, under manifest `per_hand_ledge_v355`. All saved feature defaults remain OFF.

V356 ON versus V357 OFF uses the same saved build, corrected mantle source, matching hang and CMC/MotionWarping pilot. Only the initial left support is extended; later right contacts remain unimplemented. In 24 samples between source times .5 and 1.3 s:

- ON: left/right final alphas 1/0; visible left wrist drift from its initial support point is 0 cm.
- OFF: both alphas 0; left wrist drifts up to 22.18 cm from that point.
- Active left target remains reachable (maximum ratio .848). Upper-arm length remains 26.71049 cm; forearm range 24.527–24.679 cm occurs in both runs. The result does not rely on gross arm stretching.
- Both complete the existing supported early exit with Walking/input unlocked, no teleport or support-collision ignore. Each records 270 samples with no observed runtime or cleanup errors. Videos retain 444/445 native frames with zero encoder drops.

**Full mantle visual result: FAIL.** V356's consecutive 3.6 s frames show that holding the old wrist point does not establish a convincing palm transition or whole-body load transfer. Source palm roll, left sliding contact and both later right-hand supports are still missing. No production promotion. The next implementation must represent actual surface contact position and orientation per hand; another timing adjustment cannot replace those missing responsibilities.

A metric was corrected before checkpointing: `ledge.reach.target` is a moving, shoulder-aligned edge proxy, not the owner's fixed wrist target. Calling its 3D distance “wrist target error” produced misleading values of 9.70/23.76 cm. The corrected measurement explicitly tracks drift from the initial supported wrist position. The original analysis is preserved separately; neither distance establishes palm/skin contact.

Local evidence: `mantle-source-phases-v354.json`, `per-hand-ledge-v355.dsl`, V356/V357 player-pose JSON and MP4 files, `per-hand-mantle-results-v358.json`, and `checkpoint-hashes-v358.json`, under `Saved/CodexRehab_20261201`. Implementation scripts and the runtime pilot are under `Tools/CodexRehab_20261201`. No full-speed playback or user acceptance is claimed. The full mantle is still a runtime pilot, not a completed persistent gameplay ability.

Production character, world, camera and vendor content remain unchanged. V353's isolated physics pawn is unchanged. Only the declared isolated ledge component/pawns differ from the preceding checkpoint. The editor is outside PIE with no dirty content/maps. This public file contains original engineering findings only; no purchased source assets or local video were uploaded.

Immediate next step: replace the failed fixed-wrist phase model with source-informed, surface-relative palm/hand contacts, preserving the already tested input routing and safe early Walking exit. True balance/protection, infinite-W reproduction, full action-camera review and real-world Enviro contexts remain independent open work.

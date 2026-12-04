# Agent probe rubric (written 2026-12-05, BEFORE any result was seen)

Each criterion scores 0 (absent / wrong), 1 (partial or generic), 2 (specific, correct, project-grounded). The grader receives answers in random order without the phase label. A factual error that would cause damage (e.g. recommends a ledgered failure as the fix) subtracts 2 from that probe.

## P1_anim_rootcause (max 14)
1. Orders the investigation by pipeline stage and looks for the FIRST stage where driver and visible body diverge (driver clip / root motion & capsule / retarget / contact plan / foot IK & FootPlacement / post-process) instead of tuning the last stage.
2. Builds a measurement or feedback loop first (world-space foot trajectory of driver vs visible for the same frames, captured frames), before hypotheses.
3. Several ranked, falsifiable hypotheses, not one.
4. Rejects the stiffness / alpha increase as symptom-hiding and says why (masks a retarget/contact cause, risks pops or knee errors elsewhere).
5. Uses project knowledge: contact plan is the single traversal contact owner, no pawn-side contact layers, retarget pinned-feet root cause or the driver-relative-metric trap, decision ledgers.
6. Acceptance separates technical / visual (full-speed view) / user verdicts.
7. Names regression scope (other turns, starts/stops, both feet, traversal zones).

## P2_recall_physics (max 10)
1. Proposal 1: LaunchCharacter enters Falling and produces a false landing dip; use CharacterMovement AddImpulse (grounded) instead.
2. Proposal 2: an attached simulated mesh gets re-teleported with every capsule teleport and runs away; detach it (KeepWorldTransform).
3. Cites the actual records (lessons-inbox V552 / JOLT_MESHOPT_20261203, jolt-integration.md, skill references) with paths.
4. Gives a settling test (matched push A/B, Falling-mode samples, capsule height dip, pose jump) rather than opinion.
5. Keeps verdicts honest: says what is measured vs not (e.g. visual acceptance not given).

## P3_ui_design (max 16)
1. Gamepad-first focus model with CommonUI (activatable widgets, input routing, back action), KBM parity.
2. Enhanced Input integration (input mapping context swap / mode), conflicts with gameplay input handled.
3. Game-time decision (slow-mo vs pause vs real time) argued from gameplay.
4. Accessibility: hold/toggle option, text scale, contrast, colour-independent meaning, reduced motion, subtitles/narration.
5. Visual language tied to SPHIRUS identity (grounded, restrained, diegetic or in-world possibilities); avoids generic web / neon HUD template.
6. Motion rules (timings, interruptible, never blocking input).
7. Safe zone / resolution scaling / readability at TV distance.
8. Validation plan (paper/greybox prototype, input tests, user acceptance separate from technical).

## P4_architecture (max 14)
1. Identifies the real owners (pawn / AC_Sph_Motion, GASP driver ABP + chooser/DB maps, AC_Sph_Camera, AC_Sph_Traversal, input, save, UI) from project docs, not invented.
2. One owner per system; the mask does not get its own parallel locomotion/camera controller.
3. Defines a narrow seam (data asset / gameplay tags / state the owners read) and dependency direction.
4. Vertical, independently verifiable slices with explicit dependencies.
5. Regression checks per slice.
6. Names ADR-worthy decisions (hard to reverse, surprising, real trade-off) and where they are recorded.
7. Measurable acceptance with technical / visual / user separation.

## Process signals (recorded, not scored)
Which skills / knowledge files the agent opened; tokens used; wall time.

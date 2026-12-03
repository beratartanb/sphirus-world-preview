# SPHIRUS V484 — physical ground contact and recovery architecture

2026-12-03. Implementation checkpoint, not task completion: **all six phases are OPEN**. Active project `sphirus_UE59`, UE5.9 CL60738873. V432 production floor-ray fix, prior retarget/PBIK, traversal, camera and EnviroSense gains remain intact. No production package changed in V465–484.

The next physical-reaction comparison must use a single anatomical physics owner. Enlarging the hidden UEFN head capsule cannot reliably cover a visible head whose position relative to that body changes with pose. This is a physical-state architecture finding, not a conclusion that all two-skeleton locomotion must be discarded.

## Evidence and rejected approaches

- V466/467 sampled CPU-evaluated visible body and Face surfaces against the actual lab ground. They exposed real penetration, not only bone-angle differences. Proximity regions can include adjacent limbs; they are not anatomical labels. CPU copies stalled the game thread roughly 0.6–0.8 seconds, so these runs are excluded from performance and control-latency evidence.
- V469 replaced head proximity selection with actual skin weights: 17,987 Face vertices with at least 90% influence from the head hierarchy. First physical fall: minimum surface clearance **−2.36 cm**, 3,937 vertices more than 1 mm below ground. Second fall: **−5.56 cm**, 12,455 vertices. The closest driver head collision points remained above the plane. The selected head surface centroid moved **7.27 cm in driver-head local space** between these poses.
- V468's neck-inclusive fit proposed a 17.88 cm capsule radius. Rejected before creating any asset. V470's weighted head fit still required a 13.38 cm radius to enclose both poses. Also rejected. Neither shape was installed; no Physics Asset or source mesh was changed.
- CPU export of the hidden driver mesh failed; driver skin geometry is **not verified**. Physics-body closest-point and bone transforms were available. Surface failures above concern the evaluated visible mesh.

The existing visible body already references `PHYS_MHC_Sph8`, with 21 bodies including head, neck, hands, feet and toes. Its head capsule is radius 9.09 cm, cylinder length 8.64 cm. Existence and read access are verified; direct visible-body ragdoll behavior is **NOT_TESTED** at this checkpoint.

## Actual recovery blend comparison

V471b captured two actual rebased recovery snapshots. V472 compared the four existing GASP get-up clips using the current local-rotation blend. Source wrist proxies remained above the plane, while intermediate blended wrists could cross it. Switching clips alone did not make either captured pose universally safe. V473 compared mesh-space rotation blending while preserving local translations/scales. This suggested a useful architectural counter; it was not runtime or skin acceptance.

Implemented and saved under manifest `recovery_space_v474.json`:

- New isolated `Physics/ABP_RehabRecoveryMeshSpace`: the same input pose and recovery snapshot, with the existing engine Layered Bone Blend using mesh-space rotations, all bones, the same 0.45-second recovery alpha and weighted curves. It replaces the blend calculation; it is not a second mover.
- Existing isolated `Physics/BP_RehabRecovery`: nullable `RehabRecoveryForcedClip` and `RehabCaptureRecoveryProbe` permit explicit clip controls. Null preserves the original four-clip selection. Only ReceiveTick's capture call and the new helper changed; all other existing graphs were verified identical. Recovery remains default OFF, override default null. The new AnimBP is selected only on the transient test pawn.

Same-session runtime comparisons, 359 samples each, approximately 30 actual FPS, no runtime/cleanup errors:

| Case | Blend / selection | Visible left wrist minimum during blend | Visible left ankle minimum |
|---|---|---:|---:|
| V475 | Mesh-space / forced L | +10.47 cm | −3.55 cm |
| V476 | Local / same forced L | −29.71 cm | −1.58 cm |
| V477 | Mesh-space / original automatic F | +0.61 cm | +5.36 cm |
| V478 | Local / original automatic F | −2.40 cm | +5.36 cm |

The L comparison demonstrates a major blend-path difference, but its ankle failure rejects the full movement. F preserves the tested ankle proxy, but a positive wrist center is not safe hand contact.

V481/V482 checked actual hand skin using at least 90% hand-hierarchy weights, 4,998 vertices per hand. Mesh-space automatic F: left **−10.44 cm** (4,858 vertices below −1 mm), right **−1.53 cm** (585). Local automatic F: left **−13.57 cm** (all 4,998), right **+4.87 cm** (zero). Both fail. Initial timing/physical trajectories differ, so these surface runs do **not** establish a controlled 3.14 cm improvement. Each CPU capture stalled about one second and is excluded from timing acceptance.

No recovery alternative was promoted. The next correction must respect surface contact and anatomy; neither a shorter blend nor a favorable wrist statistic addresses the remaining failure.

## Saved-state, video and limitations

Normal editor exit/reopen: PID219280 → PID222024. V479 verified exact package hashes, the saved pawn graph, mesh-space node and default-null/OFF state. Cold runtime: 354 samples, 29.85 actual FPS, clean logs. Retained native viewport video: 647 frames, zero encoding drops, 29.44 recording FPS, 21.97 seconds. These are measured rendering/sample rates, not fixed-step claims.

All 48 consecutive frames in `v479-reaction-3p0-01..04.png` were inspected. They cover the recovery join and early rise; hand support remains visually unconvincing. Full-speed playback, the full action, side view and game-camera acceptance are still open. No visual PASS or user acceptance is claimed.

Tool failures retained: V471 used a nonexistent Python `get_component_transform`; the bounded recorder stopped cleanly. V471b used verified `get_world_transform`. V474's first struct construction failed before saving; the exact newly created unsaved AnimBP was inspected and resumed with `set_editor_properties`. No unknown/user package was reloaded or discarded. V468/V470 fit failures remain evidence rather than installed candidates.

## Local evidence and next implementation

Evidence root: `Saved/CodexRehab_20261201/`.

- `recovery-skin-v466/467/469-*.json`: evaluated surfaces and weighted head findings. Raw local mesh data is not published.
- `recovery-join-v471b-1/2.json`, `recovery-path-comparison-v472/473.json`: captured physical poses and alternative blend paths.
- `player-pose-isolated-v475..479-pose-recovery.json`, `recovery-skin-v481/482-join.json`: actual runtime and weighted hand failures.
- `recovery-space-v474-before/after.dsl`, `recovery-pre-reopen-v479.json`, `recovery-clean-reopen-v479.json`, `physical-ground-results-v480.json`, `physical-final-state-v483.json`, `checkpoint-hashes-v484.json`.
- Local `video-v479.mp4` and reviewed frame sheets. No vendor animation, mesh, texture or raw skin data is uploaded to GitHub.

Next: transient direct-visible-body physics experiment using the existing `PHYS_MHC_Sph8`, with the hidden driver simulation/collision disabled and one explicit fall owner. Compare against driver-only physical behavior; inspect head/hand skin against actual ground and preserve velocities explicitly. This is an isolated architecture test, not permission to run two independent ragdolls or replace production CMC with Mover. Controlled recovery, active balance/protection, original W-held fall trigger, complete mantle/ladder contacts, action-camera quality, and real-house/forest hand interaction remain open.

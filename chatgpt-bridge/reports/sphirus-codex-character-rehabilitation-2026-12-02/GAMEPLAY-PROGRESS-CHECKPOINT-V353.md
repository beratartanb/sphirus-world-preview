# SPHIRUS — Gameplay progress checkpoint V353

2026-12-03. Active project: `C:/Users/berat/Documents/Unreal Projects/sphirus_UE59`, Unreal 5.9.0 CL60738873. This is a working checkpoint: **all six phases are OPEN**. New mechanics remain in isolated test assets with defaults OFF. No production promotion or whole-character acceptance is claimed.

Following the user's priority change, work advanced from retarget diagnosis into control return, contact ownership, camera ordering and physical reaction ownership. V353 adds per-hand Enviro ownership and a tested transition from a short physical response to a stronger physical fall. It preserves the prior PBIK, source-retarget, ladder, camera and movement-control work. There was no new joint-angle tuning loop.

Previous broad checkpoint: [V329](GAMEPLAY-PROGRESS-CHECKPOINT-V329.md). Local detailed evidence is under `Saved/CodexRehab_20261201`; scripts under `Tools/CodexRehab_20261201`. This public document contains original engineering findings, not purchased assets or their source data. Recorded media remains local.

## Implemented and tested

| Change | Direct evidence | Acceptance boundary |
|---|---|---|
| Independent Enviro hand ownership | V338 OFF sets both open-pose weights to 1 when only the left hand touches. V339 ON gives left/right 1/0; V340 right contact gives 0/1. | Isolated pawn only. Other hand contexts and the real house/forest are not accepted. |
| Release from environmental contact during real movement | V341 W input moves the character 225.38 cm. Contact blend falls below .02 within 7 samples / .2333 s after sensing ends. Final Walking, input unlocked, both open and grip overlays zero. | Native consecutive frames inspected; full-speed and hardware-input acceptance remain open. |
| Short physical reaction during get-up | V345b ON versus V346 OFF: same physical impact, same montage phase. ON starts upper-body simulation next sample / .0333 s, keeps pelvis and legs kinematic, keeps get-up montage playing and clears its simulation after the short response. OFF produces no partial simulation. | This is a bounded torso response, not a complete balance or stumble system. |
| Stronger collision supersedes the short response | V351 ON versus V352 OFF, same final build and two physical projectiles. Second capsule impulse is 45607.83 in both. OFF ignores it during the .5 s cooldown. ON starts full physical fall one sample / .0333 s later. | Threshold remains the existing heuristic; no claim of validated human balance. |
| Recovery follows the resulting physical pose | V351 initially uses `M_ragdoll_getup_stand_F`; after the opposite-side second impact, physical-pose selection chooses `M_ragdoll_getup_stand_R`. | Two observed pose selections, not universal directional or terrain coverage. |
| Earlier control gains retained | V348 at actual 43.83 FPS: support-ready at 5.37956 s; +Y velocity becomes positive next sample (.02348 s), exceeds 10 cm/s on the following sample (.04747 s). Final Walking/unlocked. | Direction injection; no hardware latency claim. V348 predates only the narrow severe-priority ReceiveHit edit. Final-build V351/352 verify impact exit, not a rerun of every previous scenario. |

All valid physics runs have no matching runtime errors in the observed log range and no cleanup errors. Both new physics flags are OFF on the saved class. The editor was left outside PIE with no dirty content or map packages.

## Actual owners and changes

`/Game/Sphirus/Test/CodexRehab_20261201/Hands/BP_RehabEnviro` now has default-OFF `RehabContextHands`. Its `GR_Posture` override calls the existing parent once. In ordinary grounded locomotion without a montage, traversal, fall, trip or competing hand owner, each Enviro alpha controls only its corresponding finger overlay. A free hand uses the source animation. No new sensor or IK solver was introduced.

The isolated true-child `ABP_RehabEnviroFlat` from V297 still substitutes the open-pose source within the test pawn. Its substitution is static: allowing the parent to handle another context does **not** establish that carry, grip or traversal hand poses are unchanged. This remains a migration gate.

`/Game/Sphirus/Test/CodexRehab_20261201/Physics/BP_RehabRecovery` now has default-OFF `RehabPartialReimpact` and `RehabSevereEscalation`:

- Existing `ReceiveHit` and IMP evaluation both excluded `FL_State == 2` (get-up). The FL2 branch also set the entire driver's physics blend to zero and repeatedly disabled simulation. Merely raising an impact flag would therefore fail or be cancelled each frame.
- The candidate gives the existing IMP timer temporary responsibility for the upper-body subtree after the initial recovery pose blend. It uses the existing `SphPhysAnim`, driver Physics Asset, motor settings, impulse limits and .35 s response duration. CMC, montage and lower-body ownership remain with their existing owners. It adds no launch, new montage or translation controller.
- Only a real moderate collision during the owned get-up is eligible. The current limited policy requires a torso bone within 5 cm of the hit according to the driver's animated Physics Asset. V343b measured approximately 3 cm. This proxy is not exact visible-skin collision, and it does not cover limbs or arbitrary support.
- A real stronger collision can now supersede that owned partial response without waiting out its cooldown. The ordinary cooldown remains in force elsewhere; the severity threshold was not reduced. On transfer, partial IMP activity is retired and the existing FL owner starts simulation next tick. Its timer cannot subsequently disable the new ragdoll.

V350 changes only the severe branch of `ReceiveHit`. The parent still runs exactly once. Backups/manifests: `context_hands_v337`, `partial_reimpact_v344`, `reimpact_escalation_v350`, under `Saved/Codex/SHME_V233_20261027/checkpoint/manifests`.

## What the images and measurements do not establish

The Enviro left-hand skin test remains clear: approximately +.367 cm from the convex fixture, zero tested vertices inside. The right-hand test remains **OPEN**: approximately 2.68 mm penetration and 41 vertices deeper than 1 mm. Close native frames show the flat contact pose, but the exact right intersection is not clearly resolved in that view. No repeated millimeter adjustment was attempted. CPU skin excludes cloth, morphs, WPO and self-collision; positive plane distance is a separation lower bound.

V345b/V346 have matching impact magnitude and montage timing. Visible head and hand differences are only about 2–3 cm; native frames show a limited response. This proves the response reaches the visible body, not that it has convincing human weight. It must not be advertised as completed natural stumbling. A 30 kg test object at 600 cm/s is a controlled fixture below the current fall threshold, not a calibrated everyday bump.

V351 consecutive frames visibly show a new physical fall. Head/hand protection, surface interaction and the resulting folded posture still need improvement. The successful selection of a different get-up does not resolve those defects. All tested bodies end with simulation off, IMP active/fire flags zero and the partial lease released. Cached `IMP_W` can retain its last inactive value after escalation; it is not applied while the owner is inactive.

No full-speed playback review is claimed. Native videos and consecutive-frame sheets were retained; inspected sheets include V339/V340 at 1.0 s, V341 at 3.2 s, V345b/V346 at 4.0 s and V351 at 4.2 s. Encoder dropped-frame counts were zero. Actual scenario FPS and whole-video FPS are recorded separately; a 60 FPS cap achieved about 44 FPS, not 60.

## Preserved traversal and camera work

V330 added a matching corrected PAS2 hang loop through the existing retarget route. Source-family pairing reduced the head/pelvis discontinuity. V335's initial runtime contact transfer preserved both wrist targets at the handoff; later support phases, proper grasp and the full mantle remain unaccepted. V334's state-zero counter was inactive and is not negative evidence against contact continuity. The full mantle remains a runtime pilot rather than a complete saved gameplay ability.

V326/V327's supported Walking exit avoids the false Falling-to-landing crouch and restores direction response within one sampled frame in those runs. Earlier ladder pause/reverse/clean release and the camera's visible-body-to-camera-to-arm evaluation order remain protected. They were not all re-tested in the V343–352 physics series. A phase remains OPEN until its integrated gameplay, anatomy and camera criteria are met.

## Evidence, failures and saved state

- `context-hands-results-v342.json`, `enviro-skin-results-v339.json`, `enviro-skin-results-v340.json` and V338–341 player-pose recordings.
- `partial-reimpact-results-v345b.json`, `-v346.json`, `-v347.json`, `-v348.json`; full per-frame `player-pose-isolated-...-pose-recovery.json` files.
- `repeat-reimpact-results-v349b.json`, `-v351.json`, `-v352.json`; actual projectile contact events distinguish body and capsule callbacks from the same collision. They are not counted as two separate impacts.
- `video-v345b.mp4`, `video-v346.mp4`, `video-v347.mp4`, `video-v348.mp4`, `video-v349b.mp4`, `video-v351.mp4`, `video-v352.mp4`, plus recorder metadata. SHA256 entries are in `checkpoint-hashes-v353.json`.
- Failed harness runs are preserved and excluded: V343 used an unavailable Python HitResult field; V345 could not serialize Unreal Name values; V349 supplied six callback parameters where the delegate requires exactly five. Corrected runs use distinct suffixes. V344's first install stopped at an unsupported `double` type name after creating two bool variables; it resumed those exact owned variables using supported `float`, then compiled/saved successfully. No failed run is counted as PASS.
- No pawn hot reload or editor restart was used. These are same-session compile/save/runtime checks, not cold-reopen validation.
- Hash comparison against V342 verifies protected production and prior candidate content unchanged, except the declared isolated recovery pawn. Earlier V342 covers the isolated Enviro change; source character, production gameplay, camera, world, vendor assets and uproject were preserved.

## Concrete next work

Keep the tested ownership fixes. Avoid widening their applicability merely because the controlled cases pass.

1. Standing jump → catch → climb: implement later per-hand contact phases and an appropriate grasp using the matching source family; check actual skin/surface support before persisting the whole mantle ability. Do not tune away a missing contact phase with extra IK weights.
2. Physical gameplay: evaluate the newly proven partial/full ownership transfer on real support, actual contact directions and recovery phases; develop protection and recovery steps. Existing single severity thresholds are not a balance controller. Infinite-W sliding remains **not reproduced and not fixed**; keep its input/CMC/root-motion trace work separate.
3. Camera: carry the saved pose-order/composition gains into complete jump, climb and fall scenarios with player look, tight geometry and full-speed review. Current test-camera visibility is not complete action-camera acceptance.
4. Hands: retain independent free-hand behavior, resolve context-specific contact poses and right-side surface contact, then test the real house and forest. No global flat-pose promotion.

Technical results, visual acceptance and user acceptance remain separate. This checkpoint is not completion of rehabilitation.

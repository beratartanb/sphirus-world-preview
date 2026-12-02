# Sphirus character rehabilitation — verified checkpoint through V115

**IN_PROGRESS — 2026-12-02. No complete motion or architecture acceptance.**

Active project: `C:/Users/berat/Documents/Unreal Projects/sphirus_UE59`, UE5.9 CL60738873. The OneDrive workspace remains the preserved older project and the staging location for owned tools. This supplements the earlier implementation checkpoint; it does not replace the six-phase task with a reporting exercise.

## Implemented and verified in isolation

An editor-only reader now records the **actual Motion Matching blend stack**, using UE public APIs. It records all playing assets/times, mirroring, stored-pose state and per-bone blend weights separately from the selected search result. It refuses other worlds/classes and active parallel evaluation. A selected clip/time alone previously hid the real blended pose and could be approximately one simulation frame behind the actual player time.

A paired reconstruction of 18 unwarped frames reproduces measured MM foot heights within **0.007501cm**. This identifies a concrete upstream cause: the existing FastFeet+Root profile makes the legs transition toward standing faster than the pelvis. In one crouch-to-standing interval the incoming pelvis coefficient is .259 while the leg coefficient is .500; the right ball bone falls nearly10cm below its root before retarget/contact processing.

The v11 counter duplicates that profile **only into the PIE AnimInstance**, then matches the two leg subtrees to the existing pelvis scale. Root and upper-body profile behavior remains unchanged. It uses public UBlendProfile setters and MotionMatchingAnimNodeLibrary overrides. No source skeleton, body proportions, source mesh or vendor profile is edited.

V111 verifies240samples, approximately30FPS, the intended per-bone weights, successful profile restoration and unchanged source skeleton-package SHA256 `9aa9c2da7f2ea45291cb17394ee0aecbc4af4cc1b543e65e476e2650c10bfa79`. Compared with V109, **all20 crouch/stand samples have matching entire source-player stacks and times within1ms**;153/240 samples match over the whole scenario. In that transition right-ball minimum changes from -9.857cm to -.405cm. This is a real upstream improvement, **not sole contact or whole-motion acceptance**.

## What still fails

| Test | Actual result | Decision |
|---|---|---|
| V110: remove complete blend profile | Four left negative sole-proxy samples, minimum -8.549cm; changed motion selection | Reject global profile removal |
| V111: coherent lower body, bounded free-foot correction on | No negative three-point samples; support gaps L.642/R.677cm; one free-knee correction reaches8.43degrees | Keep isolated; not accepted |
| V112: coherent lower body, free-foot correction off | Free knee matches its pre-contact pose; one left heel proxy reaches -.559cm | Remaining contact conflict |
| V113: V112 with proportion-adapted driver mesh and original AnimBP class | Same left heel failure (-.561cm); support gaps L.642/R.542cm | Proportions alone do not solve it |
| V114: evaluated surface at the free-heel failure |32,334 CPU-skinned vertices; left minimum -1.114cm, right -.502cm;84vertices more than1mm below the real flat floor | Three-point sole model underestimates penetration |
| V115: actual limb reach allowed, same surface check |Left -1.109cm/right -.502cm, still84vertices below1mm | Reject extension limit as this failure's remedy |

V114/V115 extraction is approximately .29–.33seconds and explicitly excluded from gameplay-performance claims. These surface checks include current skeletal deformation but **exclude morph targets, cloth and WPO**. They do not establish full rendered skin, garment or self-collision acceptance.

In V112 the uncorrected free heel is about4.11cm above the floor before the contact owner's pelvis shift, then -.56cm after it. Support and swing constraints therefore need to be solved with a calibrated foot surface, not accepted from three favorable point values. Further blind pelvis/foot scalar tuning is not a supported next step.

## Visual evidence and scope

Native-rate local videos V109–V115 are retained with recording metadata; no encoder drops were reported. Actual scenario rate for full V109–V113 runs is about30FPS. This is not proof of60/120FPS or full-speed visual acceptance. Twenty-four consecutive V111 crouch/stand frames, twelve V109 frames and twelve V110 frames were inspected. The known temporary QA-camera height snap yields a blurred transition frame; dark floor and far-limb occlusion limit surface review. Gameplay camera quality remains open.

Important local evidence:
- `Saved/CodexRehab_20261201/paired-stack-height-v109.json`
- `Saved/CodexRehab_20261201/player-pose-candidate-v111-coherent-legs.json`
- `Saved/CodexRehab_20261201/player-pose-candidate-v112-coherent-free-original.json`
- `Saved/CodexRehab_20261201/player-pose-candidate-v113-coherent-proportional.json`
- `Saved/CodexRehab_20261201/player-skin-candidate-v114-free-heel-skin.json`
- `Saved/CodexRehab_20261201/player-skin-candidate-v115-coherent-full-reach-skin.json`
- `Saved/CodexRehab_20261201/video/plant-v111-coherent-legs.mp4` and corresponding V109–V115 recordings.
- Owned code: `Tools/CodexRehab_20261201/SphirusAnimationCompat`, `player_pose_record.py`, `player_skin_snapshot.py`, `reconstruct_stack_height.py`.

## Production state and next work

This checkpoint adds **no production character/Blueprint/profile change**. Earlier saved fixes, including disabling the duplicate crouch/step-height compensation (`SZ_On=0`), remain intact. Plugin v9/v10 files were backed up and hash-checked before installing v10/v11; the plugin stays default disabled and is enabled only for the test editor launch. The project descriptor hash is unchanged. After V115, PIE is stopped, no packages are dirty, and all five diagnostic CVars are restored to zero. No source assets, third-party files or raw mesh data are published.

**Phase1 remains open:** preserve the proven coherent-blend experiment; validate/replace the incomplete sole representation against current evaluated surfaces, then resolve the remaining support/free-limb conflict and run movement/visual regressions before any production promotion. Direct MetaHuman versus dual-skeleton architecture is not decided by these tests; the blend defect occurs upstream of that boundary.

**Phases2–6 remain open:** standing high-ledge capture, player-controlled ladder/traversal, control handoff and sliding ownership; physical stumble/fall/recovery; reliable core traversal; the actual gameplay action camera; remaining moves and contextual hands. No new claims of completion for them. Technical motion acceptance: FAIL/PARTIAL. Visual acceptance: REVIEW_REQUIRED. User acceptance: PENDING.

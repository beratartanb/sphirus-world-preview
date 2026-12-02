# Sphirus character rehabilitation — architecture checkpoint V122

**IN_PROGRESS. All six phases remain open. This is not technical, visual or user acceptance.**

Active project: `C:/Users/berat/Documents/Unreal Projects/sphirus_UE59`, UE5.9 CL60738873. Earlier production changes remain checkpointed; V116–V122 modified only isolated test assets, the default-disabled owned experiment plugin, recording tools and documentation. No character appearance, source mesh, world, save or vendor animation edit in these iterations.

## What changed

The three-point sole model missed actual heel/forefoot geometry. A new isolated `ABP_NativeSurfaceEnvelope` replaces those geometry samples **inside the existing contact owner**, using58 left/63 right points from the current test mesh reference surface. It introduces no additional actor/pelvis writer. The original `ABP_NativeGroundReference` comparator is unchanged.

The recorder now captures the30 influencing bone transforms every simulation frame. Offline linear skinning evaluates3,418 left and3,423 right foot-region vertices against the verified flat lab floor. V117 andV118 independent checks agree with Unreal CPU skin to .001142cm. CPU extraction itself calls RefreshBoneTransforms; before/after transforms were verified unchanged in those checks. This model excludes morphs, cloth, WPO, whole-body collision and nonplanar surfaces. Foot regions use bone-weight side, avoiding overlapping ankle-radius neighborhoods. Raw geometry remains local.

## Why the apparently improved candidate was rejected

V119 recorded240 input-driven frames at29.98 actual FPS. No evaluated foot-region vertex penetrated the floor, but supported surface gaps remained up to1.039cm left/.418cm right. At t5.006137s the left knee changed from149.704° in the FK-only visible-body comparison to178.776° in the contact result. The foot target was18.198cm from FK in XY while actor velocity was zero. A clean floor-clearance table concealed an anatomical problem.

V120b disabled native locking only in the isolated PIE instance and restored it afterward. The crouch/stand stop phase differed, so that interval cannot support an exact paired claim. Later right-foot stop samples at almost identical clip times still produced a near179° knee with and without locking. Global unlock is not a solution.

Engine source and V121 telemetry identify our reference-contract error:

- Native `GatherLegDataFromInputs` uses the IK reference as `FootTransformCS`.
- Both `FindPelvisOffsetRangeForLimb` and `FinalizeFootAlignment` derive `DesiredExtension` from that reference, not the actual FK foot.
- Our sole-to-plane projection changed this desired extension. V121 measured increases over actual FK up to8.806cm left/9.143cm right. In a right support frame, FK84.676cm became reference87.589cm and final87.594cm, almost the full87.6cm chain length.
- The header exposes `AllPlantedFeet`, but the installed implementation does not read `PelvisSettings.PelvisHeightMode`. Merely switching that property is not a verified remedy.

V12 plugin added a default-OFF `FKReferenceReach` counter, tightening the existing common virtual-plane interval to actual FK reach. V122 confirms the reference no longer grants extra extension; support straightening alarms dropped to zero. **The candidate still fails:** the coupled plane lowered the pelvis by up to9.813cm and left free-foot surface penetration reached7.895cm in four frames. The clearance correction correctly refused its4cm bound. Increasing that bound would conceal the design defect. The counter was restored to0 and is not promoted.

## Independent engineering decision

The tested common virtual-plane workaround is not a sustainable final contact architecture. Sole geometry, authored anatomical reach, support classification and free-limb collision must be represented separately. This rejects our own intermediate workaround; it does not prove that every dual-skeleton architecture is wrong or that direct MetaHuman retargeting is superior. The earlier coherent pelvis/leg blend-profile finding remains independently supported, with source package unchanged.

The next isolated comparison replaces FootPlacement/LegIK with the engine's existing public PBIK solver. It does not stack another solver afterward. Actual FK chain geometry and real surface targets are separate. Initial scope: flat grounded locomotion, no world lock, no temporal contact policy, stretch disabled, bounded targets/pelvis and explicit residuals. Before broadening it, validate free-limb fidelity, bone lengths, target feasibility, per-frame skin and visible transitions.

Earlier PBIK failures are retained and informed this test: StrengthAlpha alone did not gate root PrePull; targets exceeded actual reach; the old sole model was incomplete; upstream SZ and motion-blend faults were still active. The new comparison uses both validity/position and strength gates, no PrePull, the corrected upstream inputs and current sole model. V13 implementation/build is in progress, not a claimed runtime success.

## Evidence and open work

Local evidence under `Saved/CodexRehab_20261201`:

- `player-skin-candidate-v117-extraction-pose-audit.json`, `native-sole-envelope-v118.json`.
- `player-pose-candidate-v118-surface-envelope-skin.json`, `player-pose-candidate-v119-envelope-clearance.json`, `player-pose-candidate-v120b-envelope-unlocked.json`.
- `player-pose-candidate-v121-fk-reference-off.json`, `player-pose-candidate-v122-fk-reference-on.json`; corresponding `reference-geometry-*`, `reference-contract-*` and `sole-skin-trace-*` analyses.
- Full viewport videos `video-v118.mp4`, `video-v119.mp4`, `video-v120b.mp4`, `video-v121.mp4`, `video-v122.mp4`, with per-run metadata and telemetry alignment. All report zero encoding drops. Whole-file FPS includes warmup/idle and is not scenario performance.
- `native-compat-plugin-v12-install.json`, verified v11 rollback and V12 build log; source in `Plugins/SphirusAnimationCompat` and the owned staging tool folder.

Twelve consecutive native frames around each of the V118 free-foot and V119 stance events were inspected. This limited, dark side view is not full-speed visual acceptance. Remaining core run/jump/stair comparisons, whole-body/self-contact, player control, standing ledge catch, contextual physical reactions, camera and world-hand interaction remain open. No asset files, raw mesh data or purchased-source files accompany this public Markdown checkpoint; Bridge latest is unchanged.

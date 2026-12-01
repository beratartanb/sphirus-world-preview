# UE 5.9 current authority and compatibility corrections

Observed 2026-12-01. This document overrides dated setup/owner claims in imported skills; it does not close production issues.

## Actual project and owners

Active: `C:/Users/berat/Documents/Unreal Projects/sphirus_UE59/sphirus.uproject`. Live build: **5.9.0-60738873+++UE5+Release-5.9**. Open map: `/Game/Sphirus/Test/L_Sph_TraversalLab_Play`, PIE false. The OneDrive ActionAdventureMovementS project is the preserved UE5.8 baseline. GameAnimationSample is a separate study project; SmartTerrain and DecalPack nested projects are asset sources, not the active player project.

Current player asset: `/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player.BP_HybridA_Player`. GASP driver `ABP_Sph_GASP`; visible MetaHuman `/Game/Sphirus/Player/GASP/ABP_Sph_Body_GASP.ABP_Sph_Body_GASP`. Visible body `SKM_MHC_Sph8_BodyMesh`, Physics Asset `PHYS_MHC_Sph8`, approved face `SKM_MHC_Sph8_FaceMesh`. Camera `AC_Sph_Camera`. These saved assets were inspected; the player was not spawned or played during readiness. Do not treat old SHME/AAMS/Core Motion/GraceRanger ownership notes as current implementation.

`Docs/AssetRegistry/motion-intake-standard.md` **section 11** supersedes old pin/guard instructions in sections 4/5/9/10. Read EK11 and current `open-issues.md`; saved retarget assets and added post-retarget contact logic are distinct. User identity/mesh edits are protected. No new player architecture is accepted by this report.

## API verification

Installed headers were read and SHA-256 recorded in `evidence/source-checks.json`. Confirmed symbols: CMC ApplyRootMotionToVelocity/HasAnimRootMotion/SetMovementMode; AnimInstance NativeThreadSafeUpdateAnimation/RootMotionMode; ActorComponent tick prerequisites; MotionWarping AddOrUpdateWarpTargetFromTransform; PhysicsControl CreateControl/CreateControlsFromLimbBones/SetControlData/SetBodyModifierMovementType; StateTree FStartParameters/BindDelegate/FinishTask; Gameplay Tags MatchesTag/MatchesTagExact/FGameplayTagQuery; Enhanced Input UInputAction/ValueType; TObjectPtr; automation test base/macros; AssetRegistry GetAssetsByPath; GEditor.

This is **header/signature verification**, not compilation, Blueprint/Python exposure verification for every symbol, ABI certification or a runtime benchmark. Quodsoler targets UE5.8; use only relevant mechanics after installed-source checks. Optional names ProximityIK/PelvisVolume/LimbTwist were not found in the inspected IKRig headers. Do not invent those APIs or assume they exist because a roadmap mentions them.

PhysicsControl is **enabled in the live editor**. A registry entry describing it as disabled is stale. The plugin's presence does not mean SPHIRUS implements active physical reactions. GASP's local Mover ragdoll sample is present on disk, not newly play-tested; Mover and the current CMC ownership cannot be interchanged silently.

## MCP surface and safety

Epic MCP uses the existing `127.0.0.1:8000/mcp`. Discover current names/schemas; current toolsets include `EditorToolset.*` and `BlueprintToolsets.*`. Old Python imports under `editor_toolset.toolsets.blueprint.BlueprintTools` do not match this installation. Python execution is unsandboxed editor game-thread code: read_me → get_symbol/search_symbols → bounded inspected code. A tool marked read-only is still checked for behavior.

English node-title searches may return zero under Turkish localization. Enumerate a bounded graph and use node class/path; the current retarget node was found that way. Never conclude a graph lacks a feature from a localized string mismatch.

Known historical failures, **not replayed**:

- Broad AnimBP/CDO struct reflection and compile-followed-by-another-Python-job caused python311 editor crashes. Do not reflect everything; use typed small reads. Later authorized graph compilation needs the existing restart/reconcile procedure.
- Nwiro widget creation hit InitializeWidgetBlueprintRoot; CoPilot animation-graph/spawn paths hit MassEntity assertions. Do not use those calls as access probes.
- Root-component swaps, Deformer undo and in-session sublevel reload have produced corrupted-looking transient state. Reconcile saved packages after restart; never overwrite the file based only on the damaged transient view.
- Bulk curve processing of 124 clips hit DDC/HTTP failures; historical mitigation was batches of five, not proof every current batch is safe.
- Delete/reload dialogs can block automation. No delete/save/reload probes on production assets.

Nwiro Integration Kit now answers read-only calls on 5353; the old CLAUDE.md Smart App Control 4551 block is historical. Nwiro Pro on 5363 refused connection. CoPilot on 30000 returns HTTP401 and its expected local session-token file is absent; do not rotate tokens, disable authentication or copy credentials into docs. Blender's client protocol works but existing 9876 does not return a valid Blender scene; the listener belonged to the Unreal process during inspection. A listening port is not application identity.

## Camera source corrections

Black Eye V2 2.0.7 source was inspected locally: its DoUpdateCamera path omits the usual ApplyCameraModifiers/Super path and writes ControlRotation. This establishes an integration risk, not a newly measured shake failure. Orbit increments need mouse-delta versus gamepad-rate distinction. Follow/LookAt/Collider assume a Black Eye camera actor. Blend-list stack support does not establish Blueprint lookup or integration in AC_Sph_Camera. Current v2 profile arrays and Mood hooks are not proof of live gameplay writers. Keep one final camera authority.

## Reference and licensing boundaries

The shared `sphirus-reference-review` adapts intake/comparison/evidence only. No Three.js generator, fal job, image generation or new world pass was run. Case `Docs/ReferenceToGame/sphirus-slice-01/case.json` is the per-image authority. ref-008 supersedes ref-003 for interior; ref-002 governs spatial context, ref-007 house language, ref-006 rear work garden, ref-004 camera composition. ref-001 does not replace the approved face. ref-005 is still-pose guidance, not timing/physics evidence. R06 is missing.

The level-art skill's `references/reference-authority.md` remains the single cross-game reference hierarchy. No new competing art hierarchy is created here. NoAI raw assets were not sent to a generative model; vendor content/reference images/engine source are not included in GitHub publication.

## Engine-registered guidance actually read

Epic AgentSkillToolset lists87 engine skills, independently of filesystem Codex skills. GetSkills retrieved and was read for `/Skills/Engine/unreal-log-triage`, SequencerControlRigSkill and SequencerCameraSkill. Discover again against the current build before use; do not copy the whole engine library into the project.

Control Rig cautions: layered track and animation layer are different; layered rigs require Backwards Solve. Prefer FromReference APIs; legacy class overloads are deprecated in the inspected guidance. Read-only GetAnimLayers uses false to avoid creation. Pose reads need evaluated state; async cancellation after an edit is not rollback. Sequencer camera transforms are driven by keyed tracks, not merely spawn pose; CurrentFocalLength/CurrentAperture are direct properties while focus is nested. Cut blending needs the actual Can Blend state. None of these authoring operations were run during readiness.

`ue_log_digest.py` was source-reviewed and run on found2.log. Existing startup AutomationTest Condition failed messages at16:30UTC and a Calysto BP_LakeSpline GetStaticMeshes handled ensure at16:31UTC predate this audit baseline19:34UTC. They are not new test executions by Codex and do not justify a clean-log claim. No production repair was attempted.

Final native Codex MCP calls: Epic current level and Nwiro PlayerStart succeeded. Blender get_scene_info returned “Connection closed before receiving any data”, while its wrapper reported isError:false: inspect response content, not only the envelope. Standalone Blender5.3 factory-scene skeleton/weights/deformation/FBX roundtrip succeeded; that is a separate capability, not live add-on success.

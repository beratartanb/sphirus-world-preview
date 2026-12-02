# Gameplay rehabilitation — checkpoint V188

2026-12-02. **Work remains in progress; all six phases are OPEN.** Active project: sphirus_UE59, Unreal 5.9.0-60738873. This checkpoint records implementation and evidence since V133, not a new readiness report or final gameplay acceptance.

## Production correction retained

Natural sprint into a 24 cm obstacle exposed a concrete control race: CT requested a simulated FL fall, then legacy ST started LS in the same frame. The current pawn had no LS timer/end lifecycle, leaving LS_On=1 after recovery and blocking Space/traversal. V160 produced no jump after recovery. The isolated ST-disabled counter restored a jump within two simulation frames.

V165b retired only ST_On in BP_HybridA_Player; verified backups also covered the two loaded isolated children whose inherited defaults became dirty. Clean-reopen V166 proved the saved correction: no orphan LS, 16 airborne jump frames, Space-to-Falling 0.066667 s. V167 confirmed the normal jog CT path remained unchanged. The earlier V133 motion-owner, evaluation-order and anatomy corrections are preserved.

This does **not** close the user's indefinite W-slide report. Natural physical falls were tested with W held, released, reversed and absent; the simulated travel remained finite in all four. Other slide/traversal paths remain open.

## Independent gameplay progress

| Area | Implemented/tested result | Acceptance and remaining work |
|---|---|---|
| Anatomy | Preserved PBIK/native-contact alternatives and prior proven fixes; stopped small-angle parameter sweeps without visible benefit | Architecture-wide comparison and complete source/driver/visible acceptance remain open |
| Standing high ledge | Isolated AC_RehabLedge/BP_RehabLedge uses real geometry and ballistic reach; 205 cm catch/hang/drop works, 230 cm is rejected, held W causes no hang travel | VISUAL FAIL for upright/raised-elbow suspension; settle/load transfer and climb/platform handoff remain open; not promoted |
| Traversal/reaction control | Isolated BP_RehabReaction stops only its owned stumble montage at the existing safe-window candidate, including zero input | Released coast improved from 880.40 cm/2.733 s to 275.97 cm/1.033 s; reverse acceleration begins one simulation frame after lock expiry. Physical support, interruption and broad regression remain open; default OFF |
| Physical fall | Natural collision distinguishes authored CT stumble from FL simulation. Removing duplicate velocity contribution in isolation reduced first pelvis speed 1200.24 to719.45 cm/s and travel662.25 to297.01 cm | Generic belly-injury recovery remains a visible failure: head discontinuity103–125 cm in one frame. Preserve actual physical pose and select compatible recovery; lower impulse alone is insufficient |
| Action camera | Isolated single-owner composition keeps seven body/contact/edge targets framed. Corrected V154 yaw input applies next frame, 102/102 stable-hang samples retain targets | Actual29.909 FPS. Dark fixture/failed hang pose, tight-space entry, rear-obstruction and real-world cases prevent overall visual PASS; production camera unchanged |
| EnviroSense | Saved BP_RehabEnviro corrects two bindings on the existing single controller: surface query to Visibility, pose reference to visible Manny | Clean-reopen left/right wall tests pass detection/cleanup. Large folded-wrist fault removed in inspected native frames. Skin, short curved contacts, interruption, existing props and actual house/forest remain open; isolated only |

### EnviroSense: a large visible defect, not tiny numerical tuning

The original controller queried VineWall, which the generic sensable wall ignored. V179 recorded69 overlap frames but0 allowed-contact frames. Changing only the query channel produced69 allowed frames.

The controller also derived palm orientation from the invisible driver's free arm while visible IK raised the wrist to the wall. V182 showed a visibly folded wrist and median146-degree forearm-to-hand directional mismatch. Changing only its mesh reference to Manny retained the same contact target while reducing that median to21degrees; inspected native frames show the hand extending naturally with the forearm. This metric compares geometric directions, not a complete anatomical joint assessment.

The saved isolated child was compiled, saved and clean-reopened before V185–V188. Left/right wall tests recorded69/70 contact frames; weights returned to zero after leaving the surface. The curved trunk fixture gave only4 contact frames, requiring short-contact review. A requested60 FPS test achieved44.25 FPS; true60/120 coverage is not claimed. All retained successful EnviroSense recordings report zero encoder drops and no runtime/cleanup errors.

The wrist's approximately3.5 cm collision distance is the existing sphere-query radius plus offset, **not proof of palm-skin contact**. Whole feature visual acceptance and user acceptance remain pending.

### Measurement corrections retained

- Montage_IsActive can become false when Stop removes the active instance while its outgoing blend continues. Do not equate active-map removal with visual blend completion.
- Existing contact curves near100 mean a free foot: SphSupport=clamp(1-contact/100). Running-flight samples are not planted-support evidence or automatically a defect.
- V154's29.28 cm camera step accompanied an intentional5.83-degree orbit input. Analyze view input and actual frame time before labeling a snap.
- Requested FPS caps, recorder frame rates and measured simulation/render rates are reported separately.

## Evidence and exact continuation

Detailed local documents: Docs/CharacterRehab_20261201/LEDGE_CHECKPOINT_V145.md, CAMERA_CHECKPOINT_V153.md, CAMERA_LOOK_CHECKPOINT_V154.md, PHYSICS_CONTROL_CHECKPOINT_V167.md, REACTION_OWNERSHIP_CHECKPOINT_V176.md, ENVIRO_CHECKPOINT_V188.md.

Local evidence root Saved/CodexRehab_20261201 contains synchronized player-pose JSON, MP4 recordings and recording metadata. Relevant summaries: reaction-control-v169.json, fall-handoff-v169.json, stumble-control-v173.json, camera-look-v154.json and enviro-results-v188.json. Native consecutive frames were inspected around recorded defects and selected comparisons; complete full-speed visual acceptance is not asserted. Public documentation is not a substitute for the retained local videos.

Next implementation: pose-preserving physical recovery selected from the actual fallen pose, and ledge load-transfer/climb exit. Continue the CT interruption/support gate, EnviroSense short-contact/occluder/rail regression and camera real-world obstruction checks independently. No new asset purchase is needed for this step.

Production SHA256:
- BP_HybridA_Player: 4c9909521b7867c5f25df8cafd67631cf6bb98b9ebbb9b03b2d7189c76a50490
- AC_Sph_Motion: 8f1ab44ef2ac84bc9fe63e5e5ccc56153a796b0cf844b02af9f24be2cdeddf9f
- AC_Sph_Camera: 53e39436cf9c7276e32b04299f358163af417027fe6265039c2765f1c111618b
- Isolated BP_RehabEnviro: 4e56a4e14fe379734c0f24df200e6bae7f1a36d1a0a83a3e2f9cabc189466c0d

checkpoint-hashes-v188.json also records the retained EnviroSense videos and telemetry hashes. Main character appearance, source meshes, vendor originals, house/world, quests, inventory and saves were not changed by these experiments. Shared lessons, tasks and asset capability/open-issue records were updated with verified documentation backups. Only this authored report is published; no purchased source files or Bridge latest state are uploaded/changed.

# Asset capability audit

Registry reviewed2026-12-01. The rows below are **documented integration state**, not a new playtest. Contradictions from live checks follow the table. Every future solution should evaluate ownership, fit, quality evidence and extension cost before custom work.

| Asset | Registry state | Capabilities / intended use | Known limits |
|---|---|---|---|
| Ultimate Traversal Animations (v1.3 / 2.0 / 2.1 / 2.2 content) | integrated (phase 1) | traversal/climb animation source; stealth sneak gait source | many InPlace duplicates; arcade clips (flips, wall run, cartwheels) must stay out of active selection; UT ledge hang has no ledge climb-up clip: exit = HangingIdle_To_4Limbs + Climb_End_toCliffTop (ends ~6 cm low, zone lifts 12 cm).; Paired clips carry no relative actor offset: offsets taken from the demo map LevelUltimateTraversals.; Clips are in-place or use per-clip root bases: MM use needs cap_norm (capsule contract), chains need join fixes (zone_data.py). Ledge / pole / ladder idles sit 38-170 cm off the neighbouring clips' root base.; Movement_Jump_InPlace = tuck jump (knees to chest), Traversal_Sneak = very low stealth walk: not the plain jump / crouch. |
| Parkour Animation Set Vol 2 (PAS2) | integrated (phase 1) | effortful climb / mantle; drop landings by height; wall-to-wall; failure reactions | most hang/tic-tac clips are IN-PLACE (root static, pelvis moves): need root extraction before root-motion use; DoubleTicTac reaches a ~4 m ledge (unrealistic for Sphirus); In-place clips (rolls, window dives, hang mantles, tic-tacs, BarelyMadeIt) had no root motion: root extracted from pelvis travel (trav_build.extract_root_xyz) on the project copies.; In-place clips with baked travel (RunningSlide_Start 678 cm, drops 27-101 cm): normalised with cap_norm 2026-12-01.; Exit clips of rolls / mantles end with the body off the root (END fixes in zone_data.py). |
| Girl Walk & Run Anims (IG_GirlWalks) | available (production use REVERTED 2026-12-01) | locomotion style states (fear, stealth); female walk/run reference | strong hip sway in walks (to be reduced on project copies only); strut/moon/skip/bouncy = stylised, not for this character |
| Electric Dreams Environment (Epic sample) | available | forest/cliff dressing reference and source; PCG assembly method; ambient audio source | lands in shared root folders (provenance list research/provenance_electric_dreams.txt); drone/camera BPs + ElectricDreams_Env map not migrated (need SP_Camera/HoverDrone C++); jungle-leaning species: check biome fit before use |
| Pine Forest - PCG Biome (EasyBiomes) | partial | forest scatter source | auto trees gave thin bare stems on this map (2026-11-06); PCG output lands in PCGPartitionActor actors |
| Smart Terrain | available | terrain material / layer reference | Sphirus landscape uses one layer + habitat texture; SmartTerrain auto material not adopted |
| Black Eye Cameras V2 | partial | camera state blending, cinematic/interaction shots | BlackEyeCameraManager skips ApplyCameraModifiers (engine shakes/modifiers stop); writes control rotation every frame by default; Follow/LookAt components only on BE camera actors; orbit look input not DeltaTime scaled |
| EnviroSense (Dankest Things) | partial | hand-to-surface contact | not integrated on the MetaHuman pawn; CoPilot anim-graph writes crash the editor; Integration facts read 2026-12-01: ABP_DT_HandIK_Left/Right and ABP_DT_AnimGraph_Extended_Output are TEMPLATE AnimBlueprints (no target skeleton); the demo ABP_Manny links ONE LinkedAnimGraph (Extended_Output) as the last node before the output pose, and the character carries BP_DT_Cpmt_HandSensingController. So the skeleton is not the blocker; open points are the hand-pose sequences (demo mannequin skeleton asset), the node insertion in ABP_Sph_GASP / ABP_Sph_Body_GASP (use the b59 graph library, not CoPilot), the component + sensor array on the pawn, and handing the visible hand to one owner (LedgeT*/LedgeA* as TZ_W does).; Integrated 2026-12-01 through the controller component only (no pack AnimBlueprint is linked): finger pose = our HandOpenW overlay for both hands at once (the pack's per-hand pose state machine is not used); the BP_SensableObjectBase test block did not trigger at 40 cm (needs closer contact / setup); handrail axis = UP vector of HandRailMesh (level rail = mesh pitch 90). |
| Story Framework 5.2 | integrated | story, interaction, save |  |
| Storyteller (name from user brief) | unknown |  | NOT FOUND on disk (Content, plugins, engines, vault cache) 2026-11-30; may be Story Framework or an owned-but-not-downloaded Fab item |
| Gravity Scatter Tool | integrated | ground detail, debris | physics steps only in its editor mode (Slate switch); keep auto collision OFF |
| PBL Database | integrated | physically based lighting |  |
| True Lens | partial | lens look | BP_TrueLens tick writes t.MaxFPS 24 (disabled by BP_GR_DayBoot) |
| Core Motion (MC_* packs) female V1/V2 + village life + fix build | partial | per-family locomotion candidates, idles, actions | whole-locomotion use REJECTED by user 2026-11-11 (stiff, less counter-rotation/bob) |
| Game Animation Sample (GASP) + Relaxed set | integrated | player locomotion base |  |
| Unarmed Locomotion Pack V02 (MandB) | integrated | hang + climb in production | added walk loop not selected by MM (round 26 revert) |
| AAMS (Advanced Action Movement System) | partial | retarget assets |  |
| Calysto water/world | integrated | pond water |  |
| Ultra Dynamic Sky | available | sky, weather |  |
| Procedural oak forest (OakForestEnv) | available | forest | product name inferred from folder; verify on Fab |
| Brushify | not-found |  | NOT FOUND on disk 2026-11-30 |
| Epic Unreal MCP (ModelContextProtocol + AllToolsets) | integrated | editor automation |  |
| Ultimate Engine CoPilot (BpGeneratorUltimate) | integrated | editor reads | writes (anim graph, spawn_actor) crash the 5.9 editor (MassEntity assert) |
| Nwiro Integration Kit | integrated | editor reads | create_widget_blueprint crashed (5.8) |
| Sphirus | present |  |  |
| SphirusHouse | present |  |  |
| PineForestPack | present |  |  |
| GraceRanger | present |  |  |
| Environment_Set | present |  |  |
| Characters | present |  |  |
| Fab | present |  |  |
| Fishermans_Cabin | present |  |  |
| InfinityAssets | present |  |  |
| Modular_Rural_Cabin | present |  |  |
| DecalPackByKatayama | present |  |  |
| ForestFloor | present |  |  |
| Real_Ivy_Pack | present |  |  |
| MetaHumans | present |  |  |
| Outfits | present |  |  |
| EditableCharacters | present |  |  |
| AutoEnvTools | present |  |  |
| PN_coniferBushes_I | present |  |  |
| Character | present |  |  |
| DustBox | present |  |  |
| ActionAdventureMovementS | present |  |  |
| GrassPackVol1 | present |  |  |
| Thepackfolder | present |  |  |
| MsvFx_Ambiance_Pack | present |  |  |
| Grooms | present |  |  |
| SmartSplineGen | present |  |  |
| SmartSharpen | present |  |  |
| Cargopants | present |  |  |
| EasyAtmos | present |  |  |
| Levels | present |  |  |
| Male_TankTop_A | present |  |  |
| Male_TankTop_D | present |  |  |
| __ExternalActors__ | present |  |  |
| Sandbox | present |  |  |
| MetaHumanHandPack | in-use | finger poses for grips / flat hand / relaxed hand on the visible body | poses are right-hand only: the left hand reuses the deltas on the mirrored bones (checked by eye on Grip only); pack README names UE 5.7; assets load in 5.9; the same pack was also installed in the 5.8 project on 2026-12-01 (identical files); open-hand weight is still one expression for both hands (grip weight is per hand since 2026-12-01) |
| Splash | present |  |  |
| __ExternalObjects__ | present |  |  |
| AI_Test | present |  |  |
| Collections | present |  |  |
| Developers | present |  |  |
| Misc | present |  |  |
| Python | present |  |  |

## Current corrections

- PhysicsControl is enabled live; registry “off” wording is stale. No active-ragdoll integration is proved.
- Integration Kit read call succeeded on5353 despite old Smart App Control history. Nwiro Pro5363 unavailable; CoPilot30000 unauthorized.
- GASP base retained. Core Motion wholesale adoption was user-rejected; Girl Walk&Run production change reverted. A purchased pack is not a mandate to select it.
- Traversal clip imports and lab start/end success do not establish dynamic reachability, cancellation or early player-control return.
- Hand Pack:71 right-hand poses do not establish mirrored-left contact quality. Inspect palm/finger joints and garment/prop intersections.
- Existing Story Framework persistence, Calysto water, Gravity Scatter/HISM and environment owners stay authoritative. PBL/database or unmeasured tool status remains unverified.

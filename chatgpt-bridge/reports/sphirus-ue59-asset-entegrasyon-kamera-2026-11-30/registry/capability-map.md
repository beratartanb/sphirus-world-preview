# SPHIRUS capability map — task -> owned assets/tools (first version 2026-11-30)

Read this before every task (rule in `README.md`). Order in "Evaluate first" = priority. `Owner` = the ONE system that owns the
behaviour today (extend it; never build a parallel one). Records: `registry.json` ids in brackets. Re-verify state in the editor:
this map is dated evidence, not proof of current wiring.

| Task | Evaluate first (owned) | Owner today | Notes / decisions |
|---|---|---|---|
| Player locomotion (walk/jog/run/sprint, starts, stops, turns) | GASP Relaxed DBs [gasp], Unarmed copies `SphU_*` [unarmed-locomotion-v02], Girl Walk&Run [girl-walk-run], Core Motion female V1/V2 [core-motion], UT 2.0 locomotion [ultimate-traversal], AAMS [aams] | `BP_HybridA_Player` + `AC_Sph_Motion` (physics/effort) + driver ABP (GASP MM, chooser) + `ABP_Sph_Body_GASP` (visible body) | Core Motion as the whole locomotion = REJECTED by user 2026-11-11 (stiff, low counter-rotation). Use CM only per-family where measured better. Walk stride revert 2026-11-30 (round 26): do not shorten stride unasked. |
| Player locomotion loops (fwd walk/run/sprint): Girl Walk&Run tried 2026-12-01 and REVERTED; walk loop = own sway-reduced copy SphN_Walk_Loop_F_Sway (PSD_Sph_N2_Walk_F_Loops) | `/Game/Sphirus/Player/GASP/DB/Girl/` | ABP_Sph_GASP CM_Vals + pawn GR_NormVals / GR_TempoVals (edit together) | starts/stops/pivots/strafes stay GASP/Dense/CM |
| Locomotion styles (fear walk, stealth/sneak, cautious) | Girl Walk&Run `AS_Walk_Fear`, `AS_Walk_Stealth` [girl-walk-run]; UT 2.2 `Traversal_Sneak_*` 8-way [ultimate-traversal]; Unarmed crouch | same as locomotion (style = DB remap, no second controller) | 2026-11-30 integration in progress (see CHANGELOG) |
| Jump, air, landing, falls, get-up | GASP land clips, Unarmed fall set, PAS2 Drop/Base midair + get-up [parkour-anim-set-v2], physics fall FL_* | `BP_HybridA_Player` (LS_*/FL_* landing tiers) | PAS2 running/standing drops by measured height = ADD candidate |
| Vault, mantle, climb, ledge hang, shimmy | Unarmed hang set (in use), PAS2 Ledge (struggle/braced), UT Ledge/Wall/Climb/LedgeWalk/Fence/Platform | `BP_HybridA_Player` (LG_*, MC_*, HC_*, WR_* blocks) | Capability table: `packs/traversal-capability-inventory.md`. Climb motion still capsule-driven (verify before changing) |
| Wall-to-wall jump, tic-tac, wall slide | PAS2 `DoubleTicTac_*`, `WallSlide_*`; UT `RunForwardTicTac*Wall` | none yet (wall steps WR_* exist) | ADD candidate |
| Ladders, narrow gaps, beams, duck-under, crawl | UT Ladder/NarrowSpace/BalanceBeam/DuckUnder/Crawl, Unarmed ladder + crawl copies | attic ladder = interaction BP; crawl in pawn | |
| Hand / wall / object contact | EnviroSense [envirosense] (content pack, not on the MetaHuman yet), body ABP ledge TwoBoneIK + palm nodes (EN_*), MetaHumanHandPack | `ABP_Sph_Body_GASP` hand IK + pawn EN_* | One owner per hand bone. CoPilot anim-graph writes crash the 5.9 editor |
| Physical reactions, ragdoll | vendor PA_UEFN_Mannequin (kept), PhysicsControl (engine, not enabled) | pawn FL_* / CT_* | |
| Camera follow/framing/states | Black Eye Camera V2 [black-eye] (plugin), `AC_Sph_Camera` | `AC_Sph_Camera` (single owner since 2026-11-12) | Black Eye used for shakes/handheld today; capability audit `research/black_eye_v2_capabilities.md` |
| Lens, exposure, DOF | True Lens [true-lens], PBL Database [pbl-database] | `AC_Sph_Camera` lens block + PPVs | BP_TrueLens tick writes t.MaxFPS 24 (BP_GR_DayBoot disables it) |
| Story, quests, interaction framework, save | Story Framework 5.2 [story-framework] (`/Game/StoryFramework`, SF interaction manager, SFSaveSlot) | SF copies under `/Game/GraceRanger/SF/` | "Storyteller": see registry record (identity check 2026-11-30) |
| Forest / natural scatter | Gravity Scatter [gravity-scatter], Pine Forest PCG Biome EasyBiomes [pine-forest-pcg], Electric Dreams PCG assemblies [electric-dreams], Oak forest [oak-forest], Kaizen PineForestPack, Environment_Set | native InstancedFoliageActor + owned MIs (`/Game/GraceRanger/Environment/Exterior20260921/`) | EasyBiomes auto trees gave thin bare stems on this map (2026-11-06) -> hand-picked debris |
| Terrain | Smart Terrain [smart-terrain], LandscapePatch, Brushify (verify ownership) | Landscape `EX_HouseValley_Landscape`, habitat texture `T_EX_RefugeHabitat` | Single landscape layer; edit habitat texture |
| Water | Calysto (`BP_LakeSpline`, `M_Lake`) | `EX_Pond_CalystoLake` | pond stays on lighting channel 1 |
| Sky, atmosphere, weather | UltraDynamicSky [uds], EasyAtmos, MsvFx ambiance, Sphirus NS_* | map lighting actors | |
| Ambient audio | ED Audio (Soundscape/MetaSounds, imported 2026-11-30) [electric-dreams], `/Game/Audio` AAMS foley + submixes | none (no ambience system yet) | Soundscape plugin enabled 2026-11-30 for ED audio |
| Editor automation | Epic Unreal MCP (8000), Ultimate Engine CoPilot (30000), Nwiro Integration Kit (5353), gated runner | runner + gsave.sh for every save | CoPilot / Nwiro: reads safe; writes crashed the editor (anim graph, spawn_actor) |

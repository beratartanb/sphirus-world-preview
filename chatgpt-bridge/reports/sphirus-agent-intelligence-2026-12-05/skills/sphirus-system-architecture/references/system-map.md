# SPHIRUS system map (2026-12-05; dated evidence - re-trace live before relying on a name)

Sources: `Docs/AssetRegistry/capability-map.md`, `CHANGELOG.md`, `open-issues.md`, `Docs/CharacterRehab_20261201/PLAYABLE-INTEGRATION.md` (Codex rehab work, playable candidate), `Docs/Camera/organic-camera-director.md`, decision ledgers. When this map and those files disagree, those files win.

| Area | Recorded owner(s) | Seams the owner already exposes | Main consumers (regression rows) | Rules |
|---|---|---|---|---|
| Player pawn / input | production `BP_HybridA_Player` (large ReceiveTick graph), playable candidate `BP_SphirusRehabCandidate` + `BP_GM_SphirusRehab`; controller `BP_PC_GR_GraceRanger`; `IA_Sph_*` / IMCs | Enhanced Input actions, pawn components | everything below | edit the huge graph surgically (bulk regeneration exhausted memory, see PLAYABLE-INTEGRATION) |
| Locomotion + biomechanics | driver ABP (GASP Motion Matching, chooser maps `CM_Vals` + pawn `GR_NormVals/GR_TempoVals`), `AC_Sph_Motion` (physics/effort, speeds) | chooser style index / DB remap, speed tiers | visible body, camera, traversal entry, footstep audio | styles are DB remaps, never a second controller; CM_Vals and pawn maps edited together |
| Visible body / retarget / deformation | `ABP_Sph_Body_GASP` (visible MetaHuman), RTG, contact plan curves | contact curves on driver clips | all motion acceptance, garments/groom | contact plan = ONLY traversal contact owner (motion-intake section 11) |
| Physical reactions / balance | pawn FL_* / CT_*, `IMP_Push` / `SphApplyContactVelocity` (CMC AddImpulse), rehab reaction/recovery components | push events, impulse budget | locomotion, camera reaction, get-up | lab methods from `sphirus-advanced-physics-human-sim` port into these owners; Jolt not in the game |
| Traversal + environment interaction | pawn `GR_TravTry` -> `AC_Sph_Traversal`; lab zones `BP_Sph_TravZone`; EnviroSense `SphEnviro`; candidate `AC_RehabLedge` | zone spec rows, eligibility, TravKind | camera framing, contact plan, input return | new move = spec row + intake; no second zone class |
| Camera | `AC_Sph_Camera` (director states, Mood hook, CS_* profiles; Black Eye inside it); candidate `AC_RehabCamera` | Mood / profile / TravKind inputs | everything visual | single camera owner; collision last; look input priority |
| World / environment | landscape, foliage HISM, water (Calysto), PCG/Gravity Scatter, lighting actors | habitat texture, owned MIs | performance, traversal routes, camera collision | AGENTS.md environment contract |
| Story / quests / masks / save | Story Framework 5.2 copies under `/Game/GraceRanger/SF/` (SF interaction manager, `SFSaveSlot`); mask story content `/Game/GraceRanger/SF/MaskJob/` (`BP_GR_MaskBench`, `BP_GR_MaskHook`, `W_GR_MaskHint`) | SF interaction/save | UI, narrative events | ability/mask SYSTEM not built yet (2026-12-05): design it as data + one state owner reading into existing owners |
| UI | none in production beyond SF hint widgets / `WBP_Sph_Comfort`; CommonUI not enabled | — | input, save (settings) | `sphirus-ui-ux-accessibility`; UI never owns gameplay state |
| Character production (face, body, hair, garments, cloth) | GD-series pipeline, Chaos Cloth garments, MetaHuman assets | — | deformation, camera close-ups | hero assets never auto-simplified |
| Tools / automation | gated runner (`manifest233`, `lock233`, `gsave.sh`), Epic MCP, Tools/MotionQA, Tools/AgentEval, Tools/AgentKnowledge | — | every editor write | one editor writer; MCP edits saved only via gsave |

## Cross-system dependency direction
Input -> pawn intent -> (CMC/root motion, locomotion selection) -> driver pose -> visible body (retarget -> contact plan -> IK) -> camera (reads pawn state + visible framing) -> UI (reads state, sends requests). Feature state (mask, quest flag, ability) is an input to these owners; owners never read feature internals and never write each other's state.

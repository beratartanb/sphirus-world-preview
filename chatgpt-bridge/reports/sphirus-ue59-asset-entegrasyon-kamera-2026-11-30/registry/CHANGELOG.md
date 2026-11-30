# Asset registry changelog

| Date | Change | Why / evidence |
|---|---|---|
| 2026-11-30 | Registry created: README (rules), capability-map, registry.json (24 curated + folder records from the disk scan), traversal capability inventory, Black Eye V2 source audit, inventory scan | user brief 2026-11-30 (kalıcı asset kabiliyet sistemi) |
| 2026-11-30 | Imported by file copy into sphirus_UE59/Content: UltimateTraversals, ParkourAnimationSet_Vol2, IG_GirlWalks (complete); EasyBiomes 6 demo maps; SmartTerrain 34 missing files; Electric Dreams content (no drone/camera BPs, no ElectricDreams_Env/Startup maps) | `Saved/UE59Work/intake/` (robocopy log, verify_*.json) |
| 2026-11-30 | sphirus.uproject: Soundscape, AudioModulation, AudioGameplay, AudioGameplayVolume enabled (ED audio) | backup `Saved/UE59Work/intake/sphirus.uproject.pre_intake_20261130` |
| 2026-11-30 | Linked from CLAUDE.md (both project folders), sphirus-game-dev-director and sphirus-project-assets skills | mandatory use |
| 2026-11-30 | Intake verified (verify_intake.json): package counts = disk, 0 missing hard deps from the copy; sample loads OK. Sources DELETED after verification: ElectricDreamsEnv (55.86 GB), PineForestPCGBiome (14.37), ActionAdventureMovementS/SmartTerrain (2.46; identical copy stays in sphirus_UE59/SmartTerrain), GirlWalkRunAnims (0.36). Disk free 69.58 -> 94.53 GB | file lists: Saved/UE59Work/intake/deleted_sources_20261130/ |
| 2026-11-30 | Girl Walk&Run: 17 clips retargeted (SphG_*), sway variants (Sway/), style DBs Fear/Stealth; runtime route proven in PIE (not yet driven by a gameplay state) | registry record girl-walk-run decisions |
| 2026-11-30 | NOTE: build_registry.py only seeded the file; records are now edited in place (keep this log) | |
| 2026-12-01 | PRODUCTION: Girl Walk&Run walk/run/sprint loops via ABP_Sph_GASP CM_Vals + pawn GR_NormVals/GR_TempoVals (+ sprint key); speeds 112/396/797, RcAnalogMin 100; NormVals[34] aligned to ABP (PSD_Sph_R_Run_Stops) | manifests girl_promote_*, girl_pawnmaps_* (verified backups) |
| 2026-12-01 | Walk loop -> sway level C (roll 11.9, lat 3.6, counter-rotation kept); run/sprint pelvis bounce x0.5/x0.4 (19.5->9.8, 23.5->9.4 cm, planted feet kept, flight lowered); pawn PS_LocoK (m_g01/m_g02): posture servo VI_* + HandOpenW/HandGripW fade to 0 above 40..100 cm/s (1 idle / crouch / swimming) = clip neck, posture, arms, hands while moving | PIE g02_run1: walk trunk 11.7->3.7 deg (clip 0.8), head fwd +9.0->-3.9, arm abd = clip; idle unchanged |

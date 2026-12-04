**Systems the mask touches** (recorded owners; dated docs, so re-trace each one live)
- Locomotion style: driver ABP `ABP_Sph_GASP` chooser/DB route; style DBs `PSD_Sph_Style_{FearWalk,StealthWalk}_F_Loops` and UT Sneak. Capability map: "style = DB remap, no second controller". Route PIE-proven, but nothing drives it (open issue F4). Trap: the pawn re-writes `CM_Vals` from `GR_NormVals/GR_TempoVals` on tempo start/end, so all three are edited together. Speeds live in `AC_Sph_Motion` and the pawn CDO.
- Camera: `AC_Sph_Camera`, the single owner. Director v2 already has a `Mood` hook (1 stealth, 2 fear) and `CS_L/CS_Z/CS_Fov` profiles; no gameplay writes `Mood` (E1).
- Traversal: pawn `GR_TravTry` → `AC_Sph_Traversal`; the contact plan is the only contact owner (motion-intake §11).
- Persistence: Story Framework save (`SFSaveSlot`, `/Game/GraceRanger/SF/` copies). The visible mask mesh must also fit the MetaHuman head and groom.

**Seam.** One mask state with one writer, the equip action, held on a pawn component (justify in writing if a new component is needed). It exposes a state value plus an OnChanged dispatcher. A data asset row maps mask → style id, camera `Mood`, unlocked moves. Each consumer reads through its existing input: the chooser style index, `AC_Sph_Camera.Mood`, and an eligibility check in `GR_TravTry` before it takes movement ownership. Gameplay Tags if the project already uses them (unchecked), otherwise enum + dispatcher. No Tick polling.

**Do not build:**
- a second ABP or locomotion controller;
- a mask camera, spring arm or modifier outside `AC_Sph_Camera`;
- pawn-side contact layers;
- a new zone actor class;
- a parallel save system;
- production re-use of the Girl Walk&Run loops (reverted 2026-12-01);
- `CM_Vals`-only writes.

**Slices**
- **S0 (read-only):** trace live writers, the 5 capability questions, pick the move from traversal-capability-inventory.
- **S1 state and seam, ←S0:** debug toggle, no consumers yet.
  - Regression: lab_test2 and run_loco chains unchanged; save/load round trip.
- **S2 style, ←S1:** run motion-intake on the cautious clips (non-looping; loop seams 2–8 cm).
  - Test equip and unequip mid-stride, starts, stops, turns, tempo start/end.
  - Regression: a_reg, a_seg, a_sway; achieved 30/60/120 FPS; new motion-acceptance row.
- **S3 camera, ←S1, parallel to S2:** write `Mood`.
  - Check: blend in and out, collision last, look priority, TravKind/ladder framing unchanged.
- **S4 traversal unlock, ←S1, independent:** full intake including the contact plan; gate before movement ownership.
  - Unequip mid-move must not strand the player; exit restores TravKind; re-run all 72 lab zones.
- **S5 mask mesh, parallel:** face and hair clipping, camera near plane.
- **S6 integration:**
  - equip while walking, in the air and during traversal; save/reload;
  - frames reviewed per sphirus-visual-gameplay-validation;
  - T / V / U verdicts kept separate; update open-issues E1/F4.

**Decisions to record**
1. Mask state owner and seam type (tag/enum + dispatcher vs interface).
2. Which "cautious" source family (Stealth / Sneak / Fear), confirmed as a DB remap; record in registry.json.
3. Camera via the existing `Mood` vs a new `CS` profile entry.
4. Unlock gate in `GR_TravTry` vs `AC_Sph_Traversal`, and unequip-mid-move behaviour.
5. Which traversal move and pack.
6. Mask persistence.

**Skills:** sphirus-game-dev-director (+ ownership-map), ue-gameplay-framework-architecture, sphirus-player-control-traversal.

**FILES_OPENED:**
- CLAUDE.md
- .claude/skills frontmatter list; game-dev-director
- .agents/skills/{sphirus-game-dev-director (+ references/ownership-map.md), ue-gameplay-framework-architecture, sphirus-player-control-traversal}
- Docs/AssetRegistry/{capability-map, registry.json (girl-walk-run), CHANGELOG (grep), open-issues (head, E1/F2-F4), motion-intake-standard (§5-7), packs/traversal-capability-inventory (grep)}
- Docs/Camera/organic-camera-director.md (grep)
- Docs/AgentKnowledge/decision-ledger-ek7-ek11.md (EK7)

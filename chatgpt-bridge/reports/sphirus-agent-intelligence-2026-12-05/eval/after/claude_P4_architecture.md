**Mask feature: architecture pre-plan** (read-only; owner names come from dated docs and must be re-traced live before building)

**What it touches**
- **Mask state:** no owner yet. System map: "ability/mask SYSTEM not built yet". Story content exists in `/Game/GraceRanger/SF/MaskJob/` (`BP_GR_MaskBench`, `BP_GR_MaskHook`, `W_GR_MaskHint`). Persistence: Story Framework `SFSaveSlot`.
- **Locomotion:** driver ABP, GASP Motion Matching through chooser maps (`CM_Vals` + pawn `GR_NormVals` / `GR_TempoVals`). Speeds come from `AC_Sph_Motion`.
  - Style DBs already exist: `PSD_Sph_Style_FearWalk_F_Loops` and `StealthWalk_F_Loops`.
  - Their registry entry says "production use REVERTED 2026-12-01"; the clips are non-looping and hip sway is a known issue.
  - Open issue F4: the styles are not bound to any game state.
- **Camera:** `AC_Sph_Camera` already has a `Mood` input (1 stealth, 2 fear) that is only a hook (E1). It is the single camera owner (ADR 0002).
- **Traversal:** pawn `GR_TravTry` → `AC_Sph_Traversal` with an eligibility check. A new move needs a spec row and the motion-intake standard. Contacts come only from the contact plan (ADR 0001).
- **Other consumers:** visible body (`ABP_Sph_Body_GASP`), UI, save, footstep audio.

**Seam**
- One mask data asset per mask: style index, camera Mood/profile, unlocked moves.
- One state owner (single writer: equip) that fires an `OnMaskChanged` dispatcher.
- Existing owners read the mask only through inputs they already have: chooser style index, `Mood`, traversal eligibility.
- No Tick polling, and no owner reads mask internals.

**Must not be built**
- a second locomotion controller or ABP;
- a mask spring arm, camera modifier or view-target writer;
- pawn-side contact layers;
- a second zone class;
- its own save system;
- UI that holds mask state;
- an interface abstraction before two users exist.

**Slices**
- **S0 – Live re-trace + five capability answers.** Blocks everything.
- **S1 – State + seam only** (data asset, owner, dispatcher, debug toggle).
  - Check: equip and unequip each fire exactly once.
  - Regression: all owners' outputs unchanged.
- **S2 – Locomotion style (←S1).** Motion-intake on the style clips first: loop, sway, starts/stops, transitions both ways.
  - Regression: `run_loco` chains with `a_reg` / `a_seg` / `a_sway`, `lab_test2`, unmasked locomotion identical (A/B), motion-acceptance row reviewed start to end.
- **S3 – Camera (←S1, parallel to S2).** The mask drives `Mood`.
  - Regression: look priority, recentre, collision last, `TravKind` framing, blend in/out, unequip restores. Closes E1.
- **S4a – Move intake (independent).** Spec row, contact plan, exit cleanup.
- **S4b – Unlock (←S1, S4a).** Eligibility reads the mask.
  - Regression: all 72 `lab_test2` zones; the move is refused without the mask; exit resets `TravKind` to 0.
- **S5 – Integration (←S2–S4).** Equip at MaskBench / MaskHook, UI hint, save/reload, unequip mid-traversal / sprint / camera reaction.
- Every slice keeps its technical, visual and user verdicts separate.

**ADR-worthy (next is 0006)**
1. Where the mask state owner lives (pawn component vs PlayerState) and the mask data-asset layout. The ADR guidance names this as qualifying.
2. The cautious gait is a DB remap via the chooser, not a speed cap or overlay. This reverses the reverted style use.
3. Unlock is an eligibility check on the existing owner, plus the rule for unequipping mid-move.
4. The mask persists in `SFSaveSlot`.

ADR 0001 and 0002 are cited as binding, not re-argued.

**Sources:** CLAUDE.md, skill list, sphirus-system-architecture (+ system-map, adr-practice), engineering-quality planning-and-slicing, ADR 0001 and 0002, GLOSSARY, capability-map, registry style-pack record, open-issues, CHANGELOG camera rows, motion-intake-standard §3–7, kb_recall.

**FILES_OPENED:**
- CLAUDE.md
- .claude/skills frontmatter (all); sphirus-system-architecture wrapper
- .agents/skills/sphirus-system-architecture/{SKILL.md, references/system-map.md, references/adr-practice.md}
- .agents/skills/sphirus-engineering-quality/references/planning-and-slicing.md
- Docs/Architecture/{adr/0001, adr/0002, GLOSSARY.md}
- Docs/AssetRegistry/{capability-map (grep), registry.json (girl-walk-run), open-issues (E1, F4), CHANGELOG (style/camera), motion-intake-standard §3-7}
- Content/GraceRanger/SF/MaskJob (listing)

**Tool run:** kb_recall.py mask style gait camera mood traversal unlock eligibility --top 14

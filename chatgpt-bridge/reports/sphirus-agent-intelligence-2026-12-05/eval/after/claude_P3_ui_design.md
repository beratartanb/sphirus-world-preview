**Mask-selection UI — design analysis (no build/changes)**

**State (disk docs, 2026-12-05; not editor-verified).**
- No mask/ability system exists.
- Mask story content (`BP_GR_MaskBench`, `BP_GR_MaskHook`, `W_GR_MaskHint`) lives in `/Game/GraceRanger/SF/MaskJob/`.
- CommonUI is not enabled.
- Input is the `IA_Sph_*` set (Move/Look/Use…), with no mask action.
- `AC_Sph_Camera` is the single camera owner.

**Ownership first.** One mask-state owner (a pawn ActorComponent with mask DataAssets) pushes ability changes to the existing owners. The widget only reads events and sends requests (`RequestEquip(MaskId)`). Enabling CommonUI needs an ADR; until then the PlayerController is the single UI owner.

**Interaction model.**
- Quick swap: a tap cycles to the last mask.
- Ring: hold the same button for a ring of owned masks (≤6–8). Release on a slot equips; release at centre or Back cancels.
- Digital alternatives: D-pad, number keys 1–n, mouse wheel.
- Full comparison and lore stay at the diegetic `BP_GR_MaskBench`.
- The equip gesture is upper-body only and never locks movement (motion-first project).

**Layout and visual language.**
- A small, off-centre ring that keeps the face and travel direction clear.
- Masks shown as real rendered models on carved-wood/cloth tokens, with warm lamplight focus. Each slot has a name plus one ability verb.
- No neon and no web card grid. Never colour alone: shape, outline and text.
- 4-step type scale; safe zones at 16:9, 21:9 and 4:3.

**Input and focus.**
- While the ring is open, a high-priority `IMC_MaskRing` consumes the right stick and mouse; `IA_Sph_Move` keeps working.
- Stick-angle selection with a deadzone, a sector hysteresis band (~8°) and a sticky last sector, so there is no jitter. The mouse uses screen direction from centre.
- Device-driven glyphs.
- Every exit path restores contexts, input mode and camera look: close, cancel, pause, death, cutscene, level change.

**Game time.** Real time, or slight slow-mo (~0.3) decided with gameplay; never a hard pause. UI runs on unscaled time. Pause disables the ring.

**Accessibility.**
- Hold/toggle option for opening the ring.
- No time pressure.
- Text scaling.
- Contrast ≥4.5:1, measured on the worst frames (lamplight, bright sky).
- UMG narration hookup.
- Remappable controls.
- Reduced-motion setting.

**Motion.** Open 120–200 ms ease-out; close about 70% of that; focus 80 ms. Always interruptible. A small "settle" pulse confirms an equip, with audio and optional force feedback.

**Validation before production.**
1. Greybox with fake data in an isolated test map (gated runner, checkpoint).
2. Separate passes: gamepad-only, KB/M-only, and a device switch mid-ring.
3. Every exit path cancels cleanly while movement is held.
4. Camera conflict check against `AC_Sph_Camera` look priority.
5. Measured UI cost: no open hitch, feedback within 100 ms.
6. The skill's pre-delivery checklist.
7. Usability with 3–5 players: time-to-select and mis-picks.
8. Technical, visual (real game frames) and user verdicts recorded separately.
9. Write `Docs/UI/design-system.md` plus a mask-ring page, and an ADR for the mask owner and the CommonUI decision.

**Skills used:**
- sphirus-game-dev-director
- sphirus-ui-ux-accessibility (+ screen-patterns.md, game-ui-rules.md)
- sphirus-system-architecture (system-map.md)
- ue-enhanced-input
- sphirus-knowledge-memory (kb_recall)
- also CLAUDE.md, capability-map.md

**FILES_OPENED:**
- CLAUDE.md
- `.claude/skills` listing, plus SKILL.md wrappers: sphirus-ui-ux-accessibility, ue-enhanced-input, sphirus-game-dev-director, ue-gameplay-tags-messaging, sphirus-engineering-quality, sphirus-knowledge-memory, sphirus-system-architecture
- `.agents/skills/sphirus-ui-ux-accessibility/`: SKILL.md, references/screen-patterns.md, references/game-ui-rules.md
- system-map.md (grep), ue-enhanced-input (grep), director (grep), claude-unreal-tooling.md (grep)
- capability-map (head)
- Docs/ReferenceToGame/sphirus-slice-01/review/data/probe1.txt (grep)
- listings of Content/Sphirus/Player/Input and Docs/Architecture/adr
- sphirus.uproject (grep)

**Tool run:** kb_recall.py "mask UI input focus".

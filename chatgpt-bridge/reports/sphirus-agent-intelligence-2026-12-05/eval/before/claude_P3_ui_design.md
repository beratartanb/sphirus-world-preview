**Mask selection — SPHIRUS design analysis (read-only; nothing changed)**

**What exists (verified on disk, 2026-12-05):**
- Masks are already content in `/Game/GraceRanger/SF/MaskJob/`: `BP_GR_MaskBench`, `BP_GR_MaskHook`, `W_GR_MaskHint`, on Story Framework 5.2.
- Input: `IA_Sph_*` in `/Game/Sphirus/Player/Input`.
- The only project widget is `WBP_Sph_Comfort`.
- CommonUI and GameplayAbilities are not enabled in `sphirus.uproject`.
- Capability check: no owned selection or radial UI asset, so this is a real gap. Confirm whether the story masks and the ability masks are the same, then extend the SF interaction/save owner rather than building a parallel one.

**Ownership:**
- A mask component on the pawn owns the owned / equipped mask state and its gameplay tag.
- One data asset per mask: name, verb, mesh, ability tag.
- Saves go through the SF save slot.
- The PlayerController owns UI and mapping contexts. The widget only shows state and sends requests.

**Interaction model:**
- **Quick swap:** tap Mask (LB / Q) to switch back to the last mask.
- **Ring:** hold to open a ring of up to 6 owned masks; select with right stick or mouse direction, release to confirm. Releasing in the centre, or pressing B / Esc / right-click, cancels.
- **Direct and stepwise selection:** 1–6, D-pad or mouse wheel. Analogue aiming is never the only way.
- **Full inspection:** `BP_GR_MaskBench` is where the player compares and reads masks.

**Layout and visual language (grounded refuge):**
- Real mask models as small rendered thumbnails, readable by silhouette, on a translucent dark backing.
- Focus: warm lamplight rim, larger scale and an outline; never colour alone.
- Name plus one ability verb under the ring.
- Off the character's face, inside safe zones, no gamey glow.

**Input and focus:**
- CommonUI, adopted as a project decision: an activatable widget routed through Enhanced Input.
- While the ring is open, a higher-priority `IMC_Sph_MaskSelect` consumes Look, so the camera stays still. Move stays active.
- The context is removed on close, cancel, pause or death.
- CommonInput glyphs switch with the device. Nothing is hard-coded, and controls are remappable.

**Game time:**
- No pause in exploration. Optional slight slow-motion (~0.5) only during danger.
- UI animates on unscaled time.
- Swapping is blocked while hanging, traversing or carrying.
- The visible change is an upper-body gesture through the existing montage owner. It never locks movement or takes the camera from `AC_Sph_Camera`.

**Accessibility:**
- Hold or toggle option, plus a "pause while selecting" option.
- Reduced motion; text scale; readable at 1080p TV distance.
- A distinct sound and haptic per mask.
- Colour-blind-safe states.

**Motion:** open/close 120–180 ms ease-out, focus snap ~80 ms. No spinning ring and no camera shake. Reduced motion is respected.

**Validation before production:**
1. Greybox widget with fake data in an isolated test map, under safe-iteration (manifest and lock). Duplicate an existing widget: Nwiro `create_widget_blueprint` crashed the editor.
2. Input tests on real hardware, not injected: gamepad only, keyboard/mouse only, and a device swap mid-selection.
3. Measure time-to-select, mis-picks and first-time understanding at the real ~30 FPS.
4. Regressions:
   - camera look is unchanged while the ring is open;
   - no input stays stuck after closing;
   - time scale is restored after cancel, pause or abort;
   - the mask survives save/load;
   - safe zones hold at 16:9, 21:9 and 4:3.
5. Technical, visual and user acceptance reported separately.

**Skills used:** sphirus-game-dev-director (invariants, ownership map, systems inventory, validation matrix), sphirus-ui-ux-accessibility, ue-enhanced-input, ue-gameplay-framework-architecture, capability-map, AGENTS.md, MASTER_PROMPT.md, ue59-compatibility.md, claude-unreal-tooling.md.

**FILES_OPENED:**
- CLAUDE.md
- .claude/skills frontmatter (all); sphirus-ui-ux-accessibility; sphirus-game-dev-director
- .agents/skills/sphirus-ui-ux-accessibility
- .agents/skills/sphirus-game-dev-director (+ references project-invariants, ownership-map, systems-inventory, validation-matrix)
- ue-enhanced-input (grep); ue-gameplay-framework-architecture (grep); claude-unreal-tooling.md (grep)
- Docs/AssetRegistry/{capability-map, registry.json} (grep)
- Docs/CodexReadiness/ue59-compatibility.md (grep)
- AGENTS.md
- MASTER_PROMPT.md (grep)
- sphirus.uproject
- Config/DefaultInput.ini (grep)
- Docs/ReferenceToGame/sphirus-slice-01/{PASS2_DUNYA.md, review/data/probe1.txt} (grep)
- Docs/Camera/organic-camera-director.md (grep)

---
name: sphirus-ui-ux-accessibility
description: SPHIRUS UI/UX design and implementation — game UI art direction (cinematic, atmospheric, diegetic-first), screen design (main/pause menu, inventory, mask selection, skill tree, interaction prompts, quest/progress, minimal contextual HUD), typography and hierarchy, UI motion, gamepad/keyboard focus and navigation, UMG/CommonUI/Enhanced Input architecture, settings, subtitles, safe zones, accessibility and UI performance. Use for any player-facing interface design, review or implementation.
---

# SPHIRUS UI, UX and accessibility

## Current state (verified on disk 2026-12-05; re-verify)
No production HUD/menu framework. Project widgets: `WBP_Sph_Comfort` (camera comfort), `W_Sphirus_HUD` (VisualMotionAcceptance test level), story hint `W_GR_MaskHint` with the mask story content in `/Game/GraceRanger/SF/MaskJob/` (Story Framework 5.2). Input actions `IA_Sph_*` in `/Game/Sphirus/Player/Input`. CommonUI / CommonInput are NOT enabled in `sphirus.uproject`. Design with them as the recommended route for any gamepad-navigated screen (activatable widget stack, input routing and Back handling, device-driven glyphs) and propose the adoption ADR (`sphirus-system-architecture`); enabling the plugin is a separate, recorded decision, never a side effect of a UI task.

## Boundary
UI never owns gameplay state: it reads state from the owning systems and sends requests (`ue-gameplay-framework-architecture`, `sphirus-save-state-progression`, mask/ability state owner when built). Input bindings and mapping contexts → `ue-enhanced-input`. Prompt timing/placement with interactions → `sphirus-interaction-traversal`. Image-level colour/value language → `sphirus-visual-art-direction`.

## Design process (before any widget is built)
1. **Player question** the screen answers, at which moment, under which pressure (exploring, danger, menu). Decide diegetic → in-world → minimal overlay → full screen, in that order of preference.
2. **Design document** for the UI system: one master file `Docs/UI/design-system.md` (tokens: type scale, colour roles, spacing, motion timings, focus style, glyph rules) plus one page file per screen for overrides. Create when the first screen is designed.
3. **Rules by priority**: [references/game-ui-rules.md](references/game-ui-rules.md) (accessibility and input first, look later).
4. **Screen pattern**: [references/screen-patterns.md](references/screen-patterns.md) for menus, inventory, mask selection, skill tree, prompts, quests, HUD, diegetic UI.
5. **Paper/greybox prototype** with fake data in an isolated test map, then the validation below. Visual identity is judged on real frames in the game lighting, not in the widget designer.

## Identity
Grounded woodland refuge, restrained cinematic authorship: quiet, tactile, warm-against-cool, materials the world already has (paper, cloth, carved wood, worn metal, lamplight), small amounts of type with generous space. UI appears when needed and leaves. Not a web dashboard, not neon sci-fi HUD, not a generic fantasy template; no permanent minimap/compass clutter by default.

## Implementation rules (UMG / CommonUI / Enhanced Input)
- Full gamepad navigation with a visible focus state; keyboard/mouse parity; glyphs from the active input device, never hard-coded.
- One UI input owner (PlayerController/UI subsystem) adds/removes mapping contexts; every opened layer has a guaranteed close path that restores input mode, mapping contexts, time dilation and camera.
- Settings persisted separately from progression saves; subtitles with size/background; colour never the only signal; readable at 1080p TV distance; safe zones and 16:9/21:9/4:3 tested.
- Event-driven widget updates (no Tick bindings), invalidation/retainer panels where measured useful.

## Validation
Gamepad only, KB/M only, device switch mid-screen, rebinding round-trip, settings persist after restart, text scaling, safe zones, reduced motion, measured UI cost; usability observation (time to complete, mistakes) is separate from technical PASS, and the user's visual acceptance is separate again. Checklist: [references/game-ui-rules.md](references/game-ui-rules.md#pre-delivery-checklist).

## Anti-patterns
Game logic in widget graphs; tick-bound widgets; hard-coded key glyphs; prompts that fight the camera framing; modal screens without a back path; colour-only state; motion that blocks input; web card grids and dashboard layouts; glowing neon frames.

## Report
Screens/widgets, owners they talk to, input/focus map, accessibility checks with verdicts, technical vs visual vs user verdicts.

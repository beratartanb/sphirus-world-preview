# Game UI rules by priority

Method adapted from nextlevelbuilder/ui-ux-pro-max-skill (MIT, @6bebbb9: priority-ordered rule categories, master + page design document, pre-delivery checklist), translated from web/mobile to a console-grade Unreal game. Web specifics (CSS, breakpoints, hover, CDN fonts, landing pages) were dropped; touch targets became gamepad focus, breakpoints became safe zones and resolution scaling, aria became UMG narration/subtitles, haptics became force feedback.

## 1. Accessibility (critical)
- Text contrast >= 4.5:1 (>= 3:1 for large text and focus indicators) against the worst-case background behind it (bright sky, snow, lamplight) - test on real frames.
- Meaning never by colour alone: add shape, icon, position or text; colour-blind-safe state palette.
- Scalable text (at least 3 steps), minimum body size readable at TV distance on 1080p; subtitles with speaker, size and background options.
- Hold/toggle alternatives for every hold interaction; no required rapid tapping; remappable controls.
- Reduced-motion setting removes non-essential motion (parallax, shake, scale pops) without removing information.
- Never time-limit reading menus; pause available wherever the game allows it.

## 2. Input and focus (critical)
- Every screen fully usable with gamepad only and with KB/M only; device switch at any moment updates glyphs and focus.
- Focus is always visible and never hidden by an overlay; a newly opened layer takes focus, closing returns it to where it was.
- Back/cancel works on every layer (B / Esc / right click) and is never destructive; destructive actions confirm.
- Directional navigation follows the visual layout; wrapping only where expected (rings, lists).
- Analogue selection (radial) always has a digital alternative (D-pad / keys / wheel).
- Input to the game is consumed explicitly while UI is open (mapping context priority), and restored on every exit path (close, cancel, pause, death, level change).

## 3. Performance
- Response to input within 100 ms (visible feedback), UI frame cost measured; no Tick-bound bindings; textures sized for the screen; no hitch on open (preload).

## 4. Layout and safe zones
- Safe zone respected; tested at 16:9, 21:9, 4:3, 1080p/1440p/4K and UI scale settings; nothing important at the screen edge on TVs.
- One primary action per screen; progressive disclosure (details on demand).
- UI keeps the character's face and the direction of travel clear.

## 5. Typography and hierarchy
- A small type scale (e.g. 4 sizes) and 2 weights; hierarchy by size, spacing and contrast before colour.
- Tabular figures for counters/timers; wrap instead of truncating names; localisation headroom (+30 % text length).
- Typeface families must carry a licence suitable for shipping (OFL or bought); record it in the asset registry.

## 6. Colour and material
- Semantic colour roles (text, muted, focus, warning, positive, disabled) defined once in the design document; SPHIRUS palette is muted and warm-against-cool; saturated accents only for focus/warning.
- UI surfaces borrow world materials (paper, cloth, wood, worn metal, lamplight) rather than flat web panels or neon glow.

## 7. Motion
- Motion shows cause and effect (where a thing came from, where it went); spatially consistent directions.
- Enter 120-250 ms ease-out, exit about 60-70 % of enter; focus change about 80 ms; list stagger 30-50 ms.
- Always interruptible, never blocks input; UI animates on unscaled time when the game is slowed or paused.
- Nothing lingers half-visible; reduced-motion respected.

## 8. Feedback and states
- Every action gets feedback (visual + audio + optional force feedback); errors/notifications never steal focus; empty states explain what to do; confirm + undo for irreversible actions.

## 9. Navigation and structure
- Back-stack integrity: returning restores the previous selection and scroll; direct paths to frequent screens (quick swap, last tab).

## Pre-delivery checklist
- [ ] Gamepad-only pass, KB/M-only pass, device switch mid-screen
- [ ] Every exit path restores input mode, mapping contexts, time dilation, camera
- [ ] Contrast measured on worst-case game frames; colour-independent states
- [ ] Text scale 3 steps, subtitles options, localisation length test
- [ ] Safe zone and aspect ratios; UI scale
- [ ] Reduced motion; motion interruptible
- [ ] Measured UI cost; no hitch on open
- [ ] Glyphs device-driven; remapping round-trip
- [ ] Technical / visual / user verdicts recorded separately

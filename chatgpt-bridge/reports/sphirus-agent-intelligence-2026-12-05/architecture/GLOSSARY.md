# SPHIRUS glossary (terms only; owners and paths live in the system map and registry)

- **Driver** - the hidden GASP mannequin whose pose Motion Matching selects and the capsule carries.
- **Visible body** - the MetaHuman the player sees, driven from the driver through the retarget and the post-retarget stages.
- **Contact plan** - offline-solved curves on a driver clip that say where hands/feet hold contact and how the body shifts; the only traversal contact owner (ADR 0001).
- **First wrong stage** - the earliest pipeline stage whose output is already wrong; fixes go there.
- **Owner** - the one object that decides a behaviour. **Consumer** - anything reading its output. **Seam** - where an owner is steered without editing its inside.
- **Zone** - a traversal-lab authored marker (`BP_Sph_TravZone`) that plays a move chain.
- **Style** - a locomotion variant selected by database remap, not a separate controller.
- **Mask** - a wearable story/ability item (story content exists in Story Framework; the ability system is not built yet).
- **TECHNICAL / VISUAL / USER verdict** - three independent acceptance records; none implies another.
- **Red-capable check** - a measurement that can fail on the specific defect and pass once it is fixed.

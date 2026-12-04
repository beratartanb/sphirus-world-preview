---
name: sphirus-system-architecture
description: "SPHIRUS system architecture and dependency discipline: map which owner each feature touches, choose the seam (data asset, gameplay tag/enum + dispatcher, interface, component) through which systems talk, keep one owner per behaviour, list each owner's consumers for regression, slice cross-system features, and record hard-to-reverse decisions as ADRs in Docs/Architecture. Use before adding a feature or system, when a change crosses locomotion/biomechanics, GASP/Motion Matching, physics/balance, traversal/contact, MetaHuman/deformation, camera, world, quests/masks/inventory/abilities or costume/cloth, and when debugging reveals no correct seam."
---

# SPHIRUS system architecture

Adapted from mattpocock/skills `codebase-design`, `domain-modeling`, `improve-codebase-architecture` (MIT) to Unreal Blueprint/C++. `ue-gameplay-framework-architecture` says WHICH framework class should hold a responsibility; this skill governs how SPHIRUS systems relate and evolve together. Ownership routing stays with `sphirus-game-dev-director`.

## Vocabulary (use these words)
- **Owner**: the one object that decides a behaviour (component, ABP, subsystem, data asset). One per behaviour.
- **Interface**: everything a caller must know to use an owner correctly - functions/events, data it reads, ordering (tick group, prerequisites), invariants, cost.
- **Seam**: where an owner can be steered without editing its inside: a data asset row, a gameplay tag / enum + event dispatcher, a Blueprint/C++ interface, a chooser input, a curve.
- **Consumer**: anything that reads an owner's output (other components, ABPs, camera, UI, save, tools). Consumers are the regression list.
- **Depth**: much behaviour behind a small interface. Prefer deep owners; a pass-through component that only forwards calls fails the **deletion test** (delete it: if complexity just moves to callers it was earning its keep; if it vanishes it was noise).
- **One adapter = a hypothetical seam, two = a real one.** Do not add an interface or abstraction until two implementations or a test double need it.

## Before building a cross-system feature
1. Map the touched owners with [references/system-map.md](references/system-map.md) and re-trace each one live (the map is dated).
2. Capability check (registry questions) - extend the owner; a new system needs a written reason why no owner fits.
3. Choose the seam: the feature WRITES one state through one writer; owners READ it through inputs they already have (chooser index, camera mood/profile, eligibility gate). No consumer polls on Tick when an event exists. Dependencies point from feature state to owners' existing inputs, never from owners into feature internals.
4. List consumers of every owner you change (asset referencers + the map) - these are the regression rows.
5. Slice vertically (`sphirus-engineering-quality` planning reference): state/seam slice first, then one consumer per slice, integration last.
6. Record decisions that are hard to reverse, surprising without context and a real trade-off as an ADR (below). Everything else stays in the task notes.

## Architecture rules for SPHIRUS
- One owner per behaviour; no parallel controllers, cameras, contact layers, zone classes, save systems.
- Visible body follows the driver; corrections live in the stage that owns them (retarget, contact plan, IK), never as an extra pawn layer.
- Data drives variation (styles, masks, moves, camera profiles are rows/assets), code drives mechanism.
- Every owner has a test surface: a lab, a harness or an offline metric that can go red. A defect with no correct seam for a regression check is an architecture finding: record it in `open-issues.md` or an ADR.
- Simple systems stay simple; inherently complex ones (balance, contact, camera direction, cloth) get the depth they need behind a small interface.

## ADRs and glossary
`Docs/Architecture/adr/NNNN-slug.md` - one paragraph: context, decision, why; optional rejected options. When a decision is replaced, write the new ADR, cite the old one in it, and mark the old one SUPERSEDED (do not delete history). Shared terms: `Docs/Architecture/GLOSSARY.md` (terms only, no implementation). Format: [references/adr-practice.md](references/adr-practice.md).

## Output
Touched owners (live-verified) - seam and data flow - what must not be built - consumers/regression rows - slices with blocking edges - ADRs written or proposed.

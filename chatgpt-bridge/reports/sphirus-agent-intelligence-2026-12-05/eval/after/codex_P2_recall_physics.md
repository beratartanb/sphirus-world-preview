**Reject both proposals as stated: each repeats a recorded SPHIRUS failure.**

1. **Grounded catch step: use the existing CMC’s `AddImpulse(dv, true)`, not `LaunchCharacter`.** Horizontal launch still entered Falling, producing a false descent/landing dip on flat support. V555/V556 compared matched real impacts: launch produced two Falling samples, minimum vertical velocity −61.61 cm/s and a 1.55 cm capsule dip; the grounded impulse produced none. This is recorded in [lessons-inbox, V552/V559](<C:/Users/berat/Documents/Unreal Projects/sphirus_UE59/Docs/AgentKnowledge/lessons-inbox.md:1243>).

   Independent lab evidence reduced maximum catch-step pose jump from **13.4→3.5 cm with Jolt** and **15.0→5.8 cm with Chaos**. These results support the momentum-transfer method; they do **not** prove convincing foot placement, balance or protection.

2. **Ragdoll: detach the simulated Chaos mesh using `KeepWorldTransform`.** Keeping it attached creates a feedback loop: pelvis motion moves the capsule, then capsule teleport moves the attached simulated bodies again. The recorded result was runaway motion, potentially leaving the world. During ragdoll, disable CMC movement and let the capsule follow the independently simulated pelvis. Coordinate the recovery handoff explicitly. Both this failure (“Traps found,” item 1) and the catch-step comparison are documented in [jolt-integration.md](<C:/Users/berat/Documents/Unreal Projects/sphirus_UE59/.agents/skills/sphirus-advanced-physics-human-sim/references/jolt-integration.md>). This transfers a method to the existing Chaos owner; it does not justify adding Jolt to production.

**Tests to settle remaining doubt, when separately authorized:**

- **Catch step:** same-build A/B, identical initial pose/support and matched real impacts, changing only launch versus grounded impulse. Record movement mode, capsule XYZ/velocity, actual impulse, visible foot contact and input response. Repeat directions, magnitudes, stance phases and slopes; review native-rate gameplay video.
- **Attachment:** isolated, bounded Chaos A/B changing only attachment. Apply a known capsule teleport during simulation and measure world-space body transforms immediately before/after; then exercise repeated pelvis-follow and get-up alignment. Detached bodies should not inherit capsule displacement. Measure visible world-space continuity separately: the lab’s **99–127 cm capsule-relative get-up “jump” was a coordinate-space artefact**, not proof of a visible pop.

Skills used: `sphirus-game-dev-director`, `sphirus-knowledge-memory`, `sphirus-engineering-quality`, `sphirus-active-physical-reactions`, `sphirus-advanced-physics-human-sim`, and `sphirus-visual-gameplay-validation`, alongside registry, acceptance and shared knowledge records.

Read-only review completed; no files changed, Unreal started, builds or network calls. New runtime checks remain **NOT_TESTED**; current live wiring and full visual/user acceptance are unverified.
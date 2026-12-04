**Use one mask-state owner to feed existing systems.** This is a read-only proposal based on saved documentation; live project/build/map and active owners remain unverified. No files changed, Unreal launched, builds, PIE, or network calls made.

- **State, interaction, persistence:** Story Framework copies under `/Game/GraceRanger/SF/`, existing MaskJob interactions, and `SFSaveSlot`. Documentation says the mask gameplay system is not built. Propose one character component owning equip validation and equipped-mask state; UI submits requests and observes results.
- **Locomotion:** `BP_HybridA_Player`, `AC_Sph_Motion`, and GASP driver `ABP_Sph_GASP`. Drive the existing style/DB-remap seam, keeping `CM_Vals`, `GR_NormVals`, and `GR_TempoVals` consistent.
- **Camera:** `AC_Sph_Camera` owns framing through `Mood` and profile inputs. Mask mood remains subordinate to action framing, player look, collision, and comfort.
- **Traversal:** `GR_TravTry → AC_Sph_Traversal`; existing zone/spec infrastructure where appropriate. Supply eligibility, not movement commands. Preserve one CMC/root-motion owner.
- **Visible character:** `ABP_Sph_Body_GASP`, retarget/contact/postprocess chain; section 11’s contact plan remains traversal-contact authority. Physics, EnviroSense, footsteps, clothing and groom are regression consumers.

The seam should be a mask definition containing stable identity, style/profile references and granted move identifier, plus one state-change dispatcher and initial-state read. Owners consume resolved inputs without inspecting mask internals or polling Tick. Ownership, equipped state and effective eligibility are distinct.

**Do not build** another locomotion controller, camera manager, contact solver, traversal-zone class, save system, generic ability framework or event bus. Do not revive retired pawn contact patches, globally replace gait with rejected Core Motion, or assume available fear/stealth clips are accepted.

Independently verifiable slices:

1. **Baseline prerequisite:** later verify live ownership, referencers and unmasked controls; choose the exact move and cautious-gait coverage.
2. **State seam, after 1:** equip/unequip through existing interaction; test invalid IDs, repeated requests, initialization, possession and SF save/load.
3. **Locomotion, after 2:** test starts/stops/pivots, backward/diagonal travel, tempo transitions, slopes, carry/interior restrictions and unmasked restoration; inspect feet and footsteps.
4. **Camera, after 2:** test blend/reversal, manual look, tight spaces, traversal/recovery precedence and comfort.
5. **Traversal, after 2 and validated intake:** test masked/unmasked eligibility, unreachable geometry, cancellation, support loss, interruption and consecutive actions. Removal blocks new entries; the traversal owner controls safe active-move exit.
6. **Integration, after 3–5:** simultaneous switching, save/load and real-route regression; synchronized full-speed source/driver/MetaHuman/gameplay-camera review at measured FPS.

Record ADRs for state lifetime/save identity, cross-owner precedence, and mid-action removal semantics; extend existing camera/contact ADRs. All runtime/visual checks: **NOT_TESTED**; user acceptance pending.

Used skills: director, architecture, engineering-quality, knowledge-memory, gameplay-framework, GASP-motion-lab, organic-camera, player-control-traversal, visual-validation. Sources: capability-map/registry, system-map, playable-integration, open-issues, motion-acceptance/intake §11, three decision ledgers, engine-verified-ue59, compatibility and camera-design docs.
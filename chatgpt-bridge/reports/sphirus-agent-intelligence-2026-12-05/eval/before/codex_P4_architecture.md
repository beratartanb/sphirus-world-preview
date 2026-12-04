Treat the mask as **gameplay state consumed by existing owners**, not a new movement system. This is a read-only design review; no files changed or Unreal/network calls occurred. Runtime checks remain **NOT_TESTED**.

Latest local evidence names `BP_SphirusRehabCandidate` and `AC_RehabCamera` in normal Play, superseding older inventory assumptions. Their inheritance and active writers require live verification before implementation.

- **Equipment/state:** locate the existing equip authority; Story Framework owns documented interaction/save integration. Propose one authoritative equipped-mask state, a data-defined effect profile, and change notifications through existing interfaces/dispatchers. UI observes this state.
- **Locomotion:** the `BP_HybridA_Player` lineage, `AC_Sph_Motion`, CMC and `ABP_Sph_GASP` retain ownership. Resolve the mask’s style into existing Chooser/DB remapping, keeping driver `CM_Vals` and pawn normal/tempo mappings coherent. Preserve the visible MetaHuman/contact/postprocess chain. Fear/stealth assets are candidates, not accepted cautious locomotion.
- **Camera:** extend the active `AC_Sph_Camera` lineage. Its documented `Mood` → `DS_St`/`DS_Fe` and `CS_*` profiles provide a candidate seam; verify inheritance and current writers. Player look, traversal framing and collision retain priority.
- **Traversal:** expose an eligibility capability to the existing `GR_TravTry`/traversal owner. Permission never bypasses geometry, reach, clearance or support checks. Reuse the existing zone/spec infrastructure where applicable.

Do not build a parallel controller, camera manager, traversal framework, event bus or save system; add mask-specific IK patches; resurrect retired pawn contact guards; or change vendor originals/approved identity. No new GAS/C++ architecture is justified by this feature alone.

Implement later in independently verifiable slices:

1. **Ownership/baseline audit:** verify live project/build/map, possession and all writers; capture unmasked behavior. Gate: explicit ownership and existing-failure inventory.
2. **State contract** (depends on 1): equip/remove and lifecycle notifications, initially without effects. Check repeated requests, initialization order, unpossess and restoration; save/load compatibility if persistence is chosen.
3. **Locomotion adapter** (2): test starts/stops/turns, backward travel, crouch, slopes, tempo transitions, indoor/carry restrictions and exact unmasked restoration.
4. **Camera adapter** (2; independent of 3): test look priority, collision/occlusion, interaction/traversal precedence, smooth switching and removal.
5. **One traversal capability** (2 plus validated motion/contact content): test denied/allowed entry, unreachable/moving supports, every interruption, removal mid-move, consecutive moves and earliest safe control return.
6. **Integration** (3–5): full-speed synchronized source/driver/visible-body review, actual gameplay routes, achieved frame-rate comparisons and performance regression. Technical, visual and user acceptance remain separate.

Record ADRs for state ownership/persistence, effect arbitration, mid-traversal unequip policy, and translation/contact authority.

Used: skills `sphirus-game-dev-director`, `ue-gameplay-framework-architecture`, `sphirus-gasp-motion-lab`, `sphirus-organic-camera-director`, `sphirus-player-control-traversal`, `sphirus-visual-gameplay-validation`; capability-map/registry, open-issues, motion-acceptance, motion-intake §11, three decision ledgers, engine-verified-ue59, organic-camera-director and EMBODIED-GAMEPLAY.
This is a **disk-evidence proposal**, not live ownership verification. No files changed; no Unreal, PIE, builds or network calls ran. All proposed runtime checks remain **NOT_TESTED**.

**Owners and seam**

- **Mask state:** Existing Story Framework copies under `/Game/GraceRanger/SF/` own interaction and `SFSaveSlot`; `MaskJob` contains story content, not a completed mask system. Propose one pawn component owning equip validation, state transitions and notifications; SF retains persistence.
- **Locomotion:** `BP_HybridA_Player`, `AC_Sph_Motion`, and `ABP_Sph_GASP` retain movement/effort and GASP selection. Drive the existing style/DB-remap seam; keep `CM_Vals` and `GR_NormVals/GR_TempoVals` consistent.
- **Camera:** `AC_Sph_Camera` retains final authority through Mood/profile inputs. Preserve player-look priority, traversal framing and final collision resolution.
- **Traversal:** `GR_TravTry → AC_Sph_Traversal` retains execution; mask state supplies eligibility. Extend existing `BP_Sph_TravZone` specifications where needed.
- **Body/contact:** Driver → retarget → contact plan in `ABP_Sph_Body_GASP` → visible MetaHuman. New clips follow motion-intake §11.

Proposed data flow: equip request → single state writer → resolved data row `{Style, CameraProfile, GrantedMove}` → existing owner inputs via change events. Consumers receive initial state explicitly; no Tick polling or access to mask internals. Unequip restores baseline. Treat “unlock” as equipped-only pending a recorded decision.

**Do not build:** another locomotion controller, camera manager, traversal-zone class, contact solver, save system, generic ability framework or speculative event bus. Do not revive pawn hand pins, fake cautious motion with slowdown/procedural sway, or modify vendor originals/approved identity.

**Independently verifiable slices**

1. **Authority/baseline gate:** Later verify live project/build/map, production versus `BP_SphirusRehabCandidate`, component overrides and referencers. Capture unmasked behavior; establish checkpoints.
2. **State/seam, depends on 1:** Equip/unequip with an observable test consumer and SF persistence. Check repeated requests, invalid IDs, initialization, respawn/load and existing story interactions.
3. **Gait, depends on 2:** One cautious style using evaluated owned sources. Check directional coverage, starts/stops/turns, crouch/jump, foot contact, audio and unmasked restoration.
4. **Camera, depends on 2:** One profile. Check hardware look, collisions, interiors, traversal overrides and blend-out.
5. **Move, depends on 2:** One eligibility gate and validated move. Check locked rejection, reachability, contacts, interruption, unequip during action and control return.
6. **Integration, depends on 3–5:** Combined transitions, save/load, falls/recovery, carry, house routes and FPS comparisons; synchronized full-speed visual review, separate technical/visual/user verdicts.

**Proposed ADRs:** state ownership/persistence; typed event/data contract; precedence and interruption policy; equipped-only versus permanent unlock.

Used: director, system-architecture, engineering-quality, gameplay-framework and visual-validation skills; capability-map/registry, system-map, open-issues, motion-acceptance/intake §11, three decision ledgers, engine-verified-ue59, compatibility and PLAYABLE-INTEGRATION. Automated recall was unavailable; knowledge files were read directly.
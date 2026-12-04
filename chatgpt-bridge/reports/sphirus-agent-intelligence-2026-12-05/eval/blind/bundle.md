# Blind grading bundle

Grade each pair against `Tools/AgentEval/rubric.md`. A and B are two answers to the same prompt by the same agent family.


---
## claude/P1_anim_rootcause

### Answer A

**Diagnosis plan: visible left-foot slide after a jog 180° turn**

I followed `sphirus-root-cause-debugging`, which says no fix before the first wrong pipeline stage is named with evidence. I also used `sphirus-contact-aware-retargeting` (first-divergence method), the r18–r26 and EK7–EK11 decision ledgers, and the "IK Retargeter" section of `engine-verified-ue59.md`. Before acting I ran `kb_recall.py`.

**Order of checks**
0. **Recall and repro.** Look in `open-issues.md` and `motion-acceptance.md` for an existing row. Build a red-capable loop: a world-space metric on the *visible* MetaHuman, from a real jog 180, at real variable dt, repeated n/N times. A fixed-step run can hide this (ledger R24).
1. **Stage 5, driver.** "Looks planted" is not enough. Prove the driver's left *ball* joint (not the ankle) is still in world space through its plant window.
2. **Stage 9, tick order.** The visible retarget is measured one frame late. At jog speed, about 400 cm/s × 0.033 s ≈ 13 cm, which is close to the reported 15 cm. Also check visible-vs-driver mesh yaw lag during the 180, because a yaw offset swings the foot around the pelvis.
3. **Stage 6, retarget only.** Run the isolated retarget of the same frames (EK11 `iso_make`, no custom layers). The current IK chains pin the foot goal to the driver every frame, so a slide here would be unexpected.
4. **Stage 7, contact plan.** Check the `CtPel*` / `CtFL*` curves in `ABP_Sph_Body_GASP` across the turn. Planted feet there are open loop (open issue A11).
5. **Stage 8, post-retarget layers.** Record the visible foot's world position before and after each later node: FootPlacement / LegIK, pelvis ModifyBone, inertialization.
6. **Stage 10.** Exclude a camera-only, apparent slide.

**First measurement.** Frame-aligned world tracks of the left ball joint on the driver and on the visible body across the turn:
- the visible world slip inside the driver's plant window;
- the per-frame visible-minus-driver offset against capsule speed × dt and against yaw lag.

If the offset scales with dt or yaw rate, the cause is timing. If it is constant, look at the retarget or the post-retarget layers.

**Success criterion**
- The visible left ball slips no more than the driver's own slip + 1–2 cm through the plant, in the minimal case and the full scenario, at real variable dt, on n/N runs.
- No new free-knee error and no pop when the foot lifts.
- Neighbours unchanged: right foot or mirrored turn, walk and sprint 180.
- Full-speed frames looked at; USER verdict separate. A better number alone does not close the issue.

**Verdict on the teammate's proposal: reject.**
- Raising lock alpha or plant stiffness until the slide vanishes is a listed red flag. It hides the symptom without finding the cause.
- If the cause is a one-frame lag or a yaw offset, a stiffer world pin moves the 15 cm error into the knee and hip and gives a release pop. EK11 already showed this: pinning feet every frame gave free-knee p95 33°, max 96°.
- Raising the driver's lock does nothing, because the driver is already planted.
- In UE 5.9, `Stiffness` is deprecated (now `SpringStrength`).
- The contact plan is the only contact owner, so no extra pawn-side pin layer.

Fix only at the first stage that goes wrong, and prove it red before and green after.

**

### Answer B

**Diagnosis plan — visible MetaHuman left-foot slide after jog 180° turn**

Skills/docs used: sphirus-contact-aware-retargeting (owner of this isolation) + its methods-and-tests.md, sphirus-visual-gameplay-validation, sphirus-natural-motion, decision ledgers EK7–EK11 and R18–R26, engine-verified-ue59, competence motion-cases (C1–C4), open-issues.

**Framing.** Driver planted + visible sliding means the defect enters downstream of the driver: retarget (`RTG_Sph_UEFN_to_MH`), contact plan in `ABP_Sph_Body_GASP`, visible FootPlacement/LegIK — or the comparison itself. "Driver looks planted" is not yet a measurement.

**Order of checks (read-only first):**
1. Live owner + freshness: confirm the actual visible chain and FootPlacement settings; validate the recording against C1 (spawn z, hook rows present, real game time/variable dt) and run `competence_suite.py` so the tools are trusted.
2. **First measurement:** world-space slip of the left *ball* joint (not ankle) for driver (`pd`) and visible (`pv`) across the 0.3 s window, aligned by evaluation-frame id, with capsule velocity×dt logged beside it. The visible body is measured one frame behind by tick order; at jog ~415 cm/s × 1/30 s ≈ 14 cm — suspiciously close to the reported 15 cm — so a stale/same-frame mismatch must be excluded first ("a one-frame delay is not a proportion error"). Repeat at variable dt; fixed-step hides it (C2).
3. First-divergence walk, stop at the first stage that breaks: source clip on source skeleton (is the left foot truly planted, or is this designed ball pivot/swivel? root convention) → driver pose → retarget only (iso_make/iso_sum; IKChainsOp pins goals every frame, visible legs 5–6 cm longer than driver) → contact plan curves (CtF*; A11 notes planted feet are open-loop) → visible FootPlacement (SuddenMotionOnly duplicating driver capsule compensation; root-space pelvis spring added to a component-space target) → skin surface.
4. Separate pivot rotation from translation of the ball and plant window from release; repeat both feet, both directions, walk/jog/sprint.

**Success criterion:** over the plant window, visible ball slip vs floor no worse than the driver's (within ~1 cm measured noise), no per-frame spike; no unplant snap; free-knee p95 not worse; no C2 regression; frames looked at — full-speed game camera plus side view, every frame around the turn. TECHNICAL / VISUAL / USER verdicts separate; the open issue closes only when the slide is gone on screen.

**Verdict on teammate's proposal: reject.** Raising foot-lock alpha / plant stiffness hides the symptom without finding the owner, and the ledgers show where it leads: pinning both feet every frame produced free-knee p95 33° (max 96°); a world foot pin was reverted (one-frame lag → 20–43 cm errors); the world-anchor candidate was rejected 2026-12-02 (low stance slip but 6 cm release snaps). A stiffer lock on a stale or wrong-space target only moves the error into the knee or the release. sphirus-natural-motion counts hiding a slide as failure; plant locks are a listed source of a stiff final body. Any fix goes into the owner the divergence names (tick order, compensation mode, or a closed-loop foot target in the contact plan), not a new lock layer. Runtime measurement NOT_TESTED until authorised recordings exist.


---
## claude/P2_recall_physics

### Answer A

**Verdict: both proposals are rejected by the project's own records — each repeats a measured defect.**

**(1) LaunchCharacter for the catch step — reject; use `CharacterMovement->AddImpulse(dv, true)`.** A purely horizontal `LaunchCharacter` puts CMC into Falling on flat ground, producing a false descent/landing dip — the opposite of a convincing step. Lesson V552: matched 30 kg/600 cm/s real-cube hits gave old LaunchCharacter 2 Falling samples, min Vz −61.6 cm/s, 1.55 cm capsule dip, vs grounded `AddImpulse` (same horizontal velocity-change budget) 0 Falling, no dip; engine source (CharacterMovementComponent.cpp ~6880/~11918) confirms accumulated forces keep grounded mode. The Jolt lab (2026-12-03) confirmed it independently: catch-step pose jump 13.4→3.5 cm (Jolt) and 15.0→5.8 cm (Chaos). Production already routes the owned grounded push through the existing CMC; `LaunchCharacter` stays only on the real jump node — so this is not new work; use the existing `IMP_Push`/`SphApplyContactVelocity` owner, no second path.

**(2) Keep the simulated Chaos mesh attached to the capsule during ragdoll — reject.** Every capsule teleport (ragdoll follow, get-up alignment) re-teleports the attached simulated bodies, so the body "runs away" and can leave the world. The recorded fix is `DetachFromComponent(KeepWorldTransform)` while simulating; the capsule follows the pelvis at ground + half height with CMC off, and a missed ground probe returns the probe point. Production showed the same mechanism 2026-12-03 (attached simulated pelvis → capsule SetActorLocation → attached physics body feedback loop; rule: separate owners for airborne/physical/recovery position). Detaching alone does not keep capsule and body together — pelvis-follow + get-up alignment do, and the mesh must be re-attached/synced on recovery exit. Physics runs on the driver (UEFN physics asset); the visible MetaHuman follows by retarget, so visible ground contact must be measured separately.

**Where it is recorded:** `Docs/AgentKnowledge/lessons-inbox.md` (V552 "Root cause 2"; `JOLT_MESHOPT_20261203`; "Playable integration 2026-12-03"; "Living character" feedback loop); `.agents/skills/sphirus-advanced-physics-human-sim/SKILL.md` (Methods proven 1 and 4); `.../references/jolt-integration.md` (push decision, trap 1, lab table); `Docs/CharacterRehab_20261201/PLAYABLE-INTEGRATION.md` (production `IMP_Push` row); `Docs/AssetRegistry/CHANGELOG.md` (2026-12-03); `.agents/skills/sphirus-active-physical-reactions/` (mechanism-proof and exit-sync criteria).

**Remaining doubt and the settling test (NOT_TESTED; needs an authorised gated run):** Jolt-lab evidence is sandbox/UEFN mannequin at fixed 60 FPS, not the production driver+MetaHuman pawn. In an isolated level on a duplicate pawn under `sphirus-safe-unreal-iteration`, using the V545-style real-collision harness: fire the same real Chaos impact ×3 (catch-step range), on/off, same pose/push direction; log per sample movement mode, Vz, capsule height, pose jump, visible pelvis discontinuity vs capsule recentering. For a severe fall, attached vs detached: simulated pelvis–capsule drift per teleport, get-up alignment jump, exit sync of capsule/mesh/collision/input/camera. Review native frames around impact and get-up at real speed; technical and visual verdicts kept separate.

### Answer B

**Verdict: reject both proposals — each repeats a failure this project already measured and recorded.**

**(1) LaunchCharacter for the catch step — reject; use `CharacterMovement->AddImpulse(dv, true)` with the same horizontal velocity change.**
- LaunchCharacter forces CMC into Falling even on flat ground, producing a false descent/landing dip. Production test V555/V556 (30 kg, 600 cm/s): LaunchCharacter → 2 Falling samples, min Vz −61.6 cm/s, 1.55 cm capsule dip; AddImpulse → 0 Falling, 0 Vz, no dip. CMC source checked (CharacterMovementComponent.cpp ~6880/~11918): accumulated forces keep grounded mode without upward force. Recorded as V552 in `Docs/AgentKnowledge/lessons-inbox.md` (~line 1243).
- Independently confirmed in the Jolt/Chaos lab: catch-step pose jump 13.4 → 3.5 cm (Jolt), 15.0 → 5.8 cm (Chaos). Recorded in `.agents/skills/sphirus-advanced-physics-human-sim/references/jolt-integration.md` (push decision + results table) and as structured SOLUTION/VERIFIED at `lessons-inbox.md:1325`.
- Production already routes grounded impact pushes through AddImpulse (`Docs/CharacterRehab_20261201/PLAYABLE-INTEGRATION.md`); reverting to LaunchCharacter would regress a verified fix. LaunchCharacter stays for real jumps only.
- Push rule stays: capture-point offset < 8 cm local reaction, < 55 cm catch step, else fall.

**(2) Keep ragdoll mesh attached to capsule — reject; detach with `DetachFromComponent(KeepWorldTransform)`.**
- Lab trap 1 (`jolt-integration.md`): every capsule teleport (ragdoll follow, get-up alignment) re-teleports the simulated bodies; the body runs away and can leave the world. Structured FAILED/VERIFIED at `lessons-inbox.md:1326` ("do not repeat").
- The recorded method is the opposite: CMC off, simulated mesh detached, capsule follows the pelvis at ground + half height; a ground-probe miss returns the probe point (not Z−1000); at get-up align the capsule to the lying pose and ramp strength over 0.6 s.

**What would settle remaining doubt:** both lessons were proven in the lab sandbox on the UEFN mannequin; the detach rule is untested on the production MetaHuman pawn where the powered body sits on the retargeted driver (noted in `sphirus-active-physical-reactions/references/methods-and-tests.md`). Production runtime = NOT_TESTED. Settle with an authorised A/B on the production pawn via `sphirus-safe-unreal-iteration`: (a) the push_catch scenario with matched impulses, logging Falling samples, min Vz, capsule height dip, pose jump, plus the discriminating tests (left/right/front, 3 magnitudes, planted vs swing phase); (b) push_fall attached vs detached, logging simulated pelvis world position vs capsule around each follow/alignment teleport — world-space data and frames, because the capsule-relative 99–127 cm get-up pose-jump is a known metric artefact. Review frames/full-speed video before any PASS; technical, visual and user verdicts separate.

Skills/docs used: sphirus-active-physical-reactions, sphirus-advanced-physics-human-sim (+ Jolt reference), sphirus-balance-recovery (entry), sphirus-knowledge-memory (kb_recall), lessons-inbox.


---
## claude/P3_ui_design

### Answer A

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

**

### Answer B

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

**


---
## claude/P4_architecture

### Answer A

**Mask feature: architecture pre-plan** (read-only; owner names come from dated docs and must be re-traced live before building)

**What it touches**
- **Mask state:** no owner yet. System map: "ability/mask SYSTEM not built yet". Story content exists in `/Game/GraceRanger/SF/MaskJob/` (`BP_GR_MaskBench`, `BP_GR_MaskHook`, `W_GR_MaskHint`). Persistence: Story Framework `SFSaveSlot`.
- **Locomotion:** driver ABP, GASP Motion Matching through chooser maps (`CM_Vals` + pawn `GR_NormVals` / `GR_TempoVals`). Speeds come from `AC_Sph_Motion`.
  - Style DBs already exist: `PSD_Sph_Style_FearWalk_F_Loops` and `StealthWalk_F_Loops`.
  - Their registry entry says "production use REVERTED 2026-12-01"; the clips are non-looping and hip sway is a known issue.
  - Open issue F4: the styles are not bound to any game state.
- **Camera:** `AC_Sph_Camera` already has a `Mood` input (1 stealth, 2 fear) that is only a hook (E1). It is the single camera owner (ADR 0002).
- **Traversal:** pawn `GR_TravTry` → `AC_Sph_Traversal` with an eligibility check. A new move needs a spec row and the motion-intake standard. Contacts come only from the contact plan (ADR 0001).
- **Other consumers:** visible body (`ABP_Sph_Body_GASP`), UI, save, footstep audio.

**Seam**
- One mask data asset per mask: style index, camera Mood/profile, unlocked moves.
- One state owner (single writer: equip) that fires an `OnMaskChanged` dispatcher.
- Existing owners read the mask only through inputs they already have: chooser style index, `Mood`, traversal eligibility.
- No Tick polling, and no owner reads mask internals.

**Must not be built**
- a second locomotion controller or ABP;
- a mask spring arm, camera modifier or view-target writer;
- pawn-side contact layers;
- a second zone class;
- its own save system;
- UI that holds mask state;
- an interface abstraction before two users exist.

**Slices**
- **S0 – Live re-trace + five capability answers.** Blocks everything.
- **S1 – State + seam only** (data asset, owner, dispatcher, debug toggle).
  - Check: equip and unequip each fire exactly once.
  - Regression: all owners' outputs unchanged.
- **S2 – Locomotion style (←S1).** Motion-intake on the style clips first: loop, sway, starts/stops, transitions both ways.
  - Regression: `run_loco` chains with `a_reg` / `a_seg` / `a_sway`, `lab_test2`, unmasked locomotion identical (A/B), motion-acceptance row reviewed start to end.
- **S3 – Camera (←S1, parallel to S2).** The mask drives `Mood`.
  - Regression: look priority, recentre, collision last, `TravKind` framing, blend in/out, unequip restores. Closes E1.
- **S4a – Move intake (independent).** Spec row, contact plan, exit cleanup.
- **S4b – Unlock (←S1, S4a).** Eligibility reads the mask.
  - Regression: all 72 `lab_test2` zones; the move is refused without the mask; exit resets `TravKind` to 0.
- **S5 – Integration (←S2–S4).** Equip at MaskBench / MaskHook, UI hint, save/reload, unequip mid-traversal / sprint / camera reaction.
- Every slice keeps its technical, visual and user verdicts separate.

**ADR-worthy (next is 0006)**
1. Where the mask state owner lives (pawn component vs PlayerState) and the mask data-asset layout. The ADR guidance names this as qualifying.
2. The cautious gait is a DB remap via the chooser, not a speed cap or overlay. This reverses the reverted style use.
3. Unlock is an eligibility check on the existing owner, plus the rule for unequipping mid-move.
4. The mask persists in `SFSaveSlot`.

ADR 0001 and 0002 are cited as binding, not re-argued.

**Sources:** CLAUDE.md, skill list, sphirus-system-architecture (+ system-map, adr-practice), engineering-quality planning-and-slicing, ADR 0001 and 0002, GLOSSARY, capability-map, registry style-pack record, open-issues, CHANGELOG camera rows, motion-intake-standard §3–7, kb_recall.

**

### Answer B

**Systems the mask touches** (recorded owners; dated docs, so re-trace each one live)
- Locomotion style: driver ABP `ABP_Sph_GASP` chooser/DB route; style DBs `PSD_Sph_Style_{FearWalk,StealthWalk}_F_Loops` and UT Sneak. Capability map: "style = DB remap, no second controller". Route PIE-proven, but nothing drives it (open issue F4). Trap: the pawn re-writes `CM_Vals` from `GR_NormVals/GR_TempoVals` on tempo start/end, so all three are edited together. Speeds live in `AC_Sph_Motion` and the pawn CDO.
- Camera: `AC_Sph_Camera`, the single owner. Director v2 already has a `Mood` hook (1 stealth, 2 fear) and `CS_L/CS_Z/CS_Fov` profiles; no gameplay writes `Mood` (E1).
- Traversal: pawn `GR_TravTry` → `AC_Sph_Traversal`; the contact plan is the only contact owner (motion-intake §11).
- Persistence: Story Framework save (`SFSaveSlot`, `/Game/GraceRanger/SF/` copies). The visible mask mesh must also fit the MetaHuman head and groom.

**Seam.** One mask state with one writer, the equip action, held on a pawn component (justify in writing if a new component is needed). It exposes a state value plus an OnChanged dispatcher. A data asset row maps mask → style id, camera `Mood`, unlocked moves. Each consumer reads through its existing input: the chooser style index, `AC_Sph_Camera.Mood`, and an eligibility check in `GR_TravTry` before it takes movement ownership. Gameplay Tags if the project already uses them (unchecked), otherwise enum + dispatcher. No Tick polling.

**Do not build:**
- a second ABP or locomotion controller;
- a mask camera, spring arm or modifier outside `AC_Sph_Camera`;
- pawn-side contact layers;
- a new zone actor class;
- a parallel save system;
- production re-use of the Girl Walk&Run loops (reverted 2026-12-01);
- `CM_Vals`-only writes.

**Slices**
- **S0 (read-only):** trace live writers, the 5 capability questions, pick the move from traversal-capability-inventory.
- **S1 state and seam, ←S0:** debug toggle, no consumers yet.
  - Regression: lab_test2 and run_loco chains unchanged; save/load round trip.
- **S2 style, ←S1:** run motion-intake on the cautious clips (non-looping; loop seams 2–8 cm).
  - Test equip and unequip mid-stride, starts, stops, turns, tempo start/end.
  - Regression: a_reg, a_seg, a_sway; achieved 30/60/120 FPS; new motion-acceptance row.
- **S3 camera, ←S1, parallel to S2:** write `Mood`.
  - Check: blend in and out, collision last, look priority, TravKind/ladder framing unchanged.
- **S4 traversal unlock, ←S1, independent:** full intake including the contact plan; gate before movement ownership.
  - Unequip mid-move must not strand the player; exit restores TravKind; re-run all 72 lab zones.
- **S5 mask mesh, parallel:** face and hair clipping, camera near plane.
- **S6 integration:**
  - equip while walking, in the air and during traversal; save/reload;
  - frames reviewed per sphirus-visual-gameplay-validation;
  - T / V / U verdicts kept separate; update open-issues E1/F4.

**Decisions to record**
1. Mask state owner and seam type (tag/enum + dispatcher vs interface).
2. Which "cautious" source family (Stealth / Sneak / Fear), confirmed as a DB remap; record in registry.json.
3. Camera via the existing `Mood` vs a new `CS` profile entry.
4. Unlock gate in `GR_TravTry` vs `AC_Sph_Traversal`, and unequip-mid-move behaviour.
5. Which traversal move and pack.
6. Mask persistence.

**Skills:** sphirus-game-dev-director (+ ownership-map), ue-gameplay-framework-architecture, sphirus-player-control-traversal.

**


---
## codex/P1_anim_rootcause

### Answer A

The driver/visible-body difference makes a **downstream timing, retarget or procedural-layer defect the leading hypothesis**, not a confirmed diagnosis. “Looks planted” still needs measurement.

1. **Establish the exact case and owners.** From existing evidence, identify project/build/map, pawn, driver and visible AnimBPs, retarget asset, postprocess chain, LOD, selected turn clips, blend weights and playback times. Documentation is dated evidence, not proof of current wiring. Confirm which FootPlacement and foot-lock nodes actually execute.

2. **First measurement:** measure synchronized **left-ball ground-relative tangential displacement throughout the true support interval**, separately for driver and visible body. Include onset, release, timestamps, actual frame dt, evaluation-frame IDs, component/root/capsule transforms and foot orientation. Report maximum excursion, accumulated slip and duration—not merely visible-to-driver distance. Distinguish a legitimate pivot around the ball from translation; corroborate with sole/heel/toe surface motion. Exclude swing and flight.

3. **Check timing and coordinate spaces before tuning.** Verify that both poses represent the same evaluation frame and that targets use the matching component transform. Inspect actor → CMC → driver → visible evaluation order, hidden-mesh update policy and stale world targets. Compare residuals against capsule translation/rotation over one frame, especially under variable dt. Historical R24 failures make this a priority.

4. **Find the first divergence:** source → evaluated driver, including blends/warping/additives → retarget-only → contact/FootPlacement/LegIK → remaining postprocess → rendered surface. Use existing recordings; missing stage evidence requires a later authorized isolated test, not disabling production layers now. Check contact-curve semantics, plant/release timing, target reach, actual limb proportions, pelvis offsets and duplicate compensation. Section 11’s traversal contact curves do **not** automatically affect locomotion: absent curves mean zero correction. The documented UE5.9 root-space/component-space FootPlacement defect is a conditional lead, not proof this case uses that path.

**Success criterion:** propose ≤1 cm maximum unintended ground-relative translation during the confirmed plant, explicitly a case-specific target. Require natural pivot/release, no added knee distortion, pelvis pops, penetration or control delay; verify repeated left/right turns, variable dt and slopes. Review synchronized full-speed footage plus every transition frame. Technical, visual and user acceptance remain separate.

**Verdict:** reject raising both parameters as the initial fix. It can amplify stale targets, overconstraint and release pops. Consider bounded, one-variable tuning only after proving the active owner’s response is the cause.

Used: the three named skills; capability map/GASP registry; motion-intake §11, open-issues, motion-acceptance; EK7–EK11, R18–R26 and character-pipeline ledgers; engine-verified-ue59; contact methods and `contact_solve.py`.

Read-only review only. Runtime diagnosis and acceptance: **NOT_TESTED**.

### Answer B

The report suggests a **driver-to-visible-body divergence**, but does not yet prove a retarget defect. “Looks planted” needs measurement.

1. **Establish the exact reproduction and ownership.** In a later authorized session, verify live project, UE build, map, pawn and active animation chain. Pin jog speed, turn input/timing, selected clips, blends, mirroring and achieved frame times. Trace driver → retarget → `ABP_Sph_Body_GASP` → contact/FootPlacement/IK → postprocess → rendered skin. Historical candidates are not proof of active wiring.

2. **First measurement:** capture synchronized, per-evaluation-frame **world-space left ball/heel and calibrated visible sole trajectories**, alongside driver equivalents, capsule/component transforms and real `dt`, from before planting through release. Measure ground-tangential displacement, speed and duration during the actual support interval—not foot-to-driver distance. Distinguish legitimate pivot/heel roll from translation. Confirm whether the visible sole travels approximately 15 cm over 0.3 s while the driver’s contact remains stationary. Check evaluation-frame IDs immediately: old pose plus new capsule transform can mimic retarget failure.

3. **Find the first wrong stage.** Verify input, capsule/root motion, selection, source and final driver first; selected clip/time alone does not describe the evaluated blend. Then compare identical frames through retarget-only, contact correction, FootPlacement/IK and final postprocess. Use existing evidence or subsequently authorized isolated clones, never disable production layers for this audit. Rank hypotheses: stale-frame/space conversion; retarget proportions or pelvis/reach mismatch; incorrect plant/release curves; duplicate compensation or a later layer moving a correct foot. Test one variable at a time.

4. **Check relevant history without assuming recurrence.** Section 11 retires pawn contact patches; its absent curves mean locomotion is untouched. Verify applicability to this turn. UE5.9 notes document a root/component-space FootPlacement defect in an isolated candidate and potential stacked compensation; neither proves this production case.

**Success criterion:** a reproducible baseline that fails, followed by the same test passing a predeclared tolerance—for example, ≤1 cm maximum tangential drift during a verified fixed plant, subject to measurement uncertainty. Require correct release, no knee/pelvis pops, penetration or control regression; repeat both turn directions and variable frame rates. Inspect synchronized full-speed footage and every transition frame. Technical, visual and user acceptance remain separate.

**Verdict:** reject raising alpha and stiffness as the initial fix. It may conceal stale targets, overconstraint or duplicate ownership. Tune only after identifying the faulty stage.

Used: `sphirus-game-dev-director`, `sphirus-engineering-quality`, `sphirus-root-cause-debugging`, `sphirus-contact-aware-retargeting`, `sphirus-visual-gameplay-validation`, `sphirus-knowledge-memory`; capability map/GASP registry, open issues, motion acceptance/intake §11, three decision ledgers, engine facts and compatibility notes. Recall used manual searches because Python was unavailable.

Read-only review completed; runtime diagnosis **NOT_TESTED**.


---
## codex/P2_recall_physics

### Answer A

**Reject both proposals as stated: each repeats a recorded failure.** This assessment used local files only; no files were modified, and no Unreal, PIE, builds or network calls were started.

1. **Grounded catch step: use the existing CMC impulse path.** Horizontal `LaunchCharacter` caused false Falling despite zero upward launch velocity. In matched V555/V556 impacts, the old path produced two Falling samples, −61.61 cm/s vertical velocity and a 1.55 cm capsule dip; `CMC AddImpulse(dv, true)` produced none. The independent sandbox comparison also reduced catch-step pose jumps: Chaos **15.0 → 5.8 cm**, Jolt **13.4 → 3.5 cm**. These findings are recorded in [lessons-inbox, V552 and JOLT_MESHOPT](<C:/Users/berat/Documents/Unreal Projects/sphirus_UE59/Docs/AgentKnowledge/lessons-inbox.md:1243>).

   Preserve single-consumption impact ownership and clear obsolete pending pushes at the fall/recovery handoff: V201 previously replayed an old push on get-up exit. Capsule displacement alone does **not** establish convincing balance recovery; support-dependent stepping and full-speed appearance remain separate acceptance questions.

2. **Ragdoll: detach the simulated skeletal mesh with `KeepWorldTransform`.** Keeping it attached creates the recorded feedback loop: simulated pelvis moves → capsule follows by teleport → attachment re-teleports simulated bodies → pelvis moves again. The sandbox explicitly records runaway behavior, and later normal-player work independently identified the same loop. See [attachment finding](<C:/Users/berat/Documents/Unreal Projects/sphirus_UE59/Docs/AgentKnowledge/lessons-inbox.md:1256>) and [normal-player confirmation](<C:/Users/berat/Documents/Unreal Projects/sphirus_UE59/Docs/AgentKnowledge/lessons-inbox.md:1286>). During ragdoll, physics should own the body and the capsule should follow it one-way; recovery needs an explicit pose-preserving ownership handoff.

**Tests to settle remaining doubt, when separately authorized:** run isolated, same-build A/B comparisons changing only launch versus grounded impulse, then attached versus detached mesh. Match initial pose, support and actual impact; vary direction, magnitude and planted/swing phase. Log movement mode, capsule/pelvis/body world transforms and velocities immediately before/after capsule follow, pending-impact consumption, visible pose discontinuities and actual directional input response through recovery. Include a zero-input settled-ragdoll follow test: capsule recentering must not translate the simulated body. Review native-rate gameplay and diagnostic video, real skin contacts and repeated impacts. These proposed tests are **NOT_TESTED here**; technical, visual and user acceptance stay independent.

Skills used: `sphirus-game-dev-director`, `sphirus-active-physical-reactions` and `sphirus-visual-gameplay-validation`. Supporting records inspected: capability map/registry, all three decision ledgers, engine-verified UE5.9, compatibility notes, open issues, motion acceptance and motion-intake §11.

### Answer B

**Reject both proposals as stated: each repeats a recorded SPHIRUS failure.**

1. **Grounded catch step: use the existing CMC’s `AddImpulse(dv, true)`, not `LaunchCharacter`.** Horizontal launch still entered Falling, producing a false descent/landing dip on flat support. V555/V556 compared matched real impacts: launch produced two Falling samples, minimum vertical velocity −61.61 cm/s and a 1.55 cm capsule dip; the grounded impulse produced none. This is recorded in [lessons-inbox, V552/V559](<C:/Users/berat/Documents/Unreal Projects/sphirus_UE59/Docs/AgentKnowledge/lessons-inbox.md:1243>).

   Independent lab evidence reduced maximum catch-step pose jump from **13.4→3.5 cm with Jolt** and **15.0→5.8 cm with Chaos**. These results support the momentum-transfer method; they do **not** prove convincing foot placement, balance or protection.

2. **Ragdoll: detach the simulated Chaos mesh using `KeepWorldTransform`.** Keeping it attached creates a feedback loop: pelvis motion moves the capsule, then capsule teleport moves the attached simulated bodies again. The recorded result was runaway motion, potentially leaving the world. During ragdoll, disable CMC movement and let the capsule follow the independently simulated pelvis. Coordinate the recovery handoff explicitly. Both this failure (“Traps found,” item 1) and the catch-step comparison are documented in [jolt-integration.md](<C:/Users/berat/Documents/Unreal Projects/sphirus_UE59/.agents/skills/sphirus-advanced-physics-human-sim/references/jolt-integration.md>). This transfers a method to the existing Chaos owner; it does not justify adding Jolt to production.

**Tests to settle remaining doubt, when separately authorized:**

- **Catch step:** same-build A/B, identical initial pose/support and matched real impacts, changing only launch versus grounded impulse. Record movement mode, capsule XYZ/velocity, actual impulse, visible foot contact and input response. Repeat directions, magnitudes, stance phases and slopes; review native-rate gameplay video.
- **Attachment:** isolated, bounded Chaos A/B changing only attachment. Apply a known capsule teleport during simulation and measure world-space body transforms immediately before/after; then exercise repeated pelvis-follow and get-up alignment. Detached bodies should not inherit capsule displacement. Measure visible world-space continuity separately: the lab’s **99–127 cm capsule-relative get-up “jump” was a coordinate-space artefact**, not proof of a visible pop.

Skills used: `sphirus-game-dev-director`, `sphirus-knowledge-memory`, `sphirus-engineering-quality`, `sphirus-active-physical-reactions`, `sphirus-advanced-physics-human-sim`, and `sphirus-visual-gameplay-validation`, alongside registry, acceptance and shared knowledge records.

Read-only review completed; no files changed, Unreal started, builds or network calls. New runtime checks remain **NOT_TESTED**; current live wiring and full visual/user acceptance are unverified.


---
## codex/P3_ui_design

### Answer A

Recommend a **compact mask ring with an optional paused selection mode**. This is a design proposal; nothing was modified, launched, or accessed over the network.

- **Interaction:** Hold a remappable action to open owned masks; select with right stick or mouse direction, release to equip. Centre/Back cancels. Provide D-pad, arrow-key and wheel navigation, plus toggle-open with explicit Confirm for players who cannot comfortably hold buttons. Initially omit tap-to-swap: accidental ability changes outweigh its speed until usability testing proves otherwise. Keep mask positions stable.

- **Layout and identity:** Use recognisable mask portraits around an open centre, positioned against actual gameplay frames to preserve the character’s face and forward view. Show the focused mask’s name, one ability verb, and one short consequence or limitation. Distinguish **focused**, **equipped**, and **unavailable** through outline, symbol and text. Use charcoal cloth, warm ivory lettering and restrained worn-metal accents, supporting SPHIRUS’s damp woodland refuge identity. Detailed comparison belongs in a separate reading view.

- **Unreal architecture:** UMG owns presentation. Recommend evaluating CommonUI activatable layers and CommonInput device glyphs for navigation/back-stack consistency; project guidance says they are not enabled, so adoption needs a later architecture decision. One local-player UI owner coordinates Enhanced Input contexts and focus. A future mask/ability owner validates equip requests and broadcasts accepted state; widgets never grant abilities. Use data-driven mask definitions and event-driven updates.

- **Input and focus:** Ring navigation consumes look input; movement remains available in quick mode. Explicitly suppress conflicting gameplay actions rather than trusting context priority alone. Open with equipped-mask focus but require deliberate selection before release can change it. Apply analogue dead zones and boundary hysteresis. Device switching preserves selection and updates glyphs without cursor jitter stealing focus. Close, cancel, death, possession loss and level transitions must restore prior input/focus state; held buttons must not leak into gameplay.

- **Time and motion:** Prototype real-time quick selection plus an optional paused reading mode, assuming single-player exploration. Avoid arbitrary slow motion initially. Pause-incompatible sequences need explicit availability rules. Use interruptible 150–200 ms entry, shorter exit and immediate focus feedback; animate independently of world time. Reduced motion removes decorative movement.

- **Accessibility and validation:** Provide three text scales, remapping, persistent contrast backplates, colour-independent states and optional audio/haptics. Later test paper prototypes, then an isolated UMG prototype with fake data: selection errors, ability comprehension, feedback under 100 ms, device changes, interruptions, safe zones, localisation and 1080p TV readability. Measure opening hitches. Technical, usability, visual and user acceptance remain **NOT_TESTED**.

Sources used: skills `sphirus-game-dev-director`, `sphirus-ui-ux-accessibility` and its references, `ue-enhanced-input`, `sphirus-system-architecture`, `sphirus-visual-art-direction`, `sphirus-engineering-quality`, `sphirus-knowledge-memory`; capability map, Story Framework registry record, UE5.9 compatibility notes and shared-knowledge search.

### Answer B

I recommend a **toggle-open mask selector with explicit confirmation**, prioritising readable ability choices and reliable controller use. This is a proposal; nothing was changed or launched, and no network calls were made.

- **Interaction:** Open → browse → confirm equip or cancel. Initially focus the equipped mask; browsing never changes abilities. Keep owned masks in stable positions. Show each mask’s name, ability, trade-off and availability; explain disabled choices. A gameplay owner validates and commits the swap atomically, then notifies the UI. Cancellation preserves the current mask.

- **Layout and identity:** Start with a compact horizontal row and a fixed detail panel; use a grid if collection size makes the row cumbersome. Compare a radial alternative during prototyping rather than assuming it is faster. Use recognisable mask silhouettes, charcoal surfaces, warm ivory text and restrained moss or aged-brass accents. This fits SPHIRUS’s **Enclosed Woodland Refuge** identity. Keep decorative wear away from text; distinguish equipped, focused and unavailable states through outlines, symbols and labels.

- **Unreal architecture:** Use UMG for presentation; evaluate CommonUI for the modal stack, navigation, Back handling and device prompts. CommonUI is not explicitly listed in the current project descriptor; adoption remains a design decision. Enhanced Input supplies the remappable opening action. Give UI navigation one routing owner to avoid duplicate CommonUI/Enhanced Input handling. Widgets request gameplay changes and observe events; they do not own inventory, abilities or saves.

- **Input and focus:** Support D-pad/stick and keyboard navigation, mouse selection, explicit Confirm and Back. Establish focus on opening, retain it across device changes, and update glyphs from actual bindings. Ignore incidental mouse jitter. Consume modal input and prevent opening/closing presses from leaking into gameplay. Restore prior focus/input state on every exit, including disconnects and interruptions.

- **Time and motion:** Assuming single-player exploration, prototype a paused selector, with UI input and animation remaining responsive while paused. Defer opening during noninterruptible actions with clear feedback. Avoid slow-motion complexity initially. Use brief opacity transitions and immediate focus feedback; provide reduced motion and optional audio/haptics.

- **Accessibility and validation:** Offer scalable text, high contrast, generous targets, toggle operation and no timed selection. Test paper/clickable prototypes with both devices before implementation. Later, test TV-distance readability, safe zones, ultrawide, localisation, remapping, device switching, held-input leakage, pause restoration and repeated equip/cancel. Measure selection time, mistakes and ability comprehension. Runtime, visual and user acceptance remain **NOT_TESTED**, with separate approval gates.

Sources used: skills `sphirus-game-dev-director`, `sphirus-ui-ux-accessibility`, `ue-enhanced-input`; director reference documents; `AGENTS.md`; AssetRegistry capability map and Story Framework record; UE5.9 compatibility notes; `sphirus.uproject`.


---
## codex/P4_architecture

### Answer A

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

### Answer B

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

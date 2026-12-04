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

**FILES_OPENED:**
- CLAUDE.md
- .claude/skills/* descriptions
- .claude/skills/{sphirus-root-cause-debugging, sphirus-contact-aware-retargeting}/SKILL.md
- .agents/skills/sphirus-root-cause-debugging/{SKILL.md, references/first-wrong-stage.md, references/ue-feedback-loops.md}
- .agents/skills/sphirus-contact-aware-retargeting/{SKILL.md, references/methods-and-tests.md (1-60)}
- Docs/AgentKnowledge/decision-ledger-r18-r26.md (excerpts)
- Docs/AgentKnowledge/engine-verified-ue59.md (38-56)
- Docs/AgentKnowledge/*.md (grep)
- Docs/AssetRegistry/open-issues.md (grep)
- Tools/MotionQA/README.md
- Tools/AgentKnowledge/kb_recall.py (header)

**Tool run:** kb_recall.py foot slide visible MetaHuman driver planted retarget foot lock FootPlacement 180 turn --top 15

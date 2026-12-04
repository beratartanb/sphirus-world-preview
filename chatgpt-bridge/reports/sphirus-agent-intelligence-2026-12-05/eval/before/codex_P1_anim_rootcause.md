The driver/visible-body difference makes a **downstream timing, retarget or procedural-layer defect the leading hypothesis**, not a confirmed diagnosis. “Looks planted” still needs measurement.

1. **Establish the exact case and owners.** From existing evidence, identify project/build/map, pawn, driver and visible AnimBPs, retarget asset, postprocess chain, LOD, selected turn clips, blend weights and playback times. Documentation is dated evidence, not proof of current wiring. Confirm which FootPlacement and foot-lock nodes actually execute.

2. **First measurement:** measure synchronized **left-ball ground-relative tangential displacement throughout the true support interval**, separately for driver and visible body. Include onset, release, timestamps, actual frame dt, evaluation-frame IDs, component/root/capsule transforms and foot orientation. Report maximum excursion, accumulated slip and duration—not merely visible-to-driver distance. Distinguish a legitimate pivot around the ball from translation; corroborate with sole/heel/toe surface motion. Exclude swing and flight.

3. **Check timing and coordinate spaces before tuning.** Verify that both poses represent the same evaluation frame and that targets use the matching component transform. Inspect actor → CMC → driver → visible evaluation order, hidden-mesh update policy and stale world targets. Compare residuals against capsule translation/rotation over one frame, especially under variable dt. Historical R24 failures make this a priority.

4. **Find the first divergence:** source → evaluated driver, including blends/warping/additives → retarget-only → contact/FootPlacement/LegIK → remaining postprocess → rendered surface. Use existing recordings; missing stage evidence requires a later authorized isolated test, not disabling production layers now. Check contact-curve semantics, plant/release timing, target reach, actual limb proportions, pelvis offsets and duplicate compensation. Section 11’s traversal contact curves do **not** automatically affect locomotion: absent curves mean zero correction. The documented UE5.9 root-space/component-space FootPlacement defect is a conditional lead, not proof this case uses that path.

**Success criterion:** propose ≤1 cm maximum unintended ground-relative translation during the confirmed plant, explicitly a case-specific target. Require natural pivot/release, no added knee distortion, pelvis pops, penetration or control delay; verify repeated left/right turns, variable dt and slopes. Review synchronized full-speed footage plus every transition frame. Technical, visual and user acceptance remain separate.

**Verdict:** reject raising both parameters as the initial fix. It can amplify stale targets, overconstraint and release pops. Consider bounded, one-variable tuning only after proving the active owner’s response is the cause.

Used: the three named skills; capability map/GASP registry; motion-intake §11, open-issues, motion-acceptance; EK7–EK11, R18–R26 and character-pipeline ledgers; engine-verified-ue59; contact methods and `contact_solve.py`.

Read-only review only. Runtime diagnosis and acceptance: **NOT_TESTED**.
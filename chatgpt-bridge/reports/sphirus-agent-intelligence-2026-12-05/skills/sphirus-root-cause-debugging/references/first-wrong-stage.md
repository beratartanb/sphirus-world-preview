# First wrong stage - stage order and the measurement per stage

Stop at the first stage whose output is already wrong. Owners and current facts: capability-map, motion-intake-standard (section 11 contact plan), `sphirus-contact-aware-retargeting`, `sphirus-human-motion-engine` motion-diagnosis, decision ledgers. Re-trace live before trusting any name below (dated 2026-12).

## Character motion (driver -> visible body)
| # | Stage | Question | Measurement |
|---|---|---|---|
| 1 | Intent / input | Did the request arrive as intended (direction, timing, magnitude)? | input log vs CMC acceleration |
| 2 | Capsule / CMC / root motion | Does the capsule move as the plan says (speed, braking, mode, root-motion source)? | capsule trajectory, movement mode samples (Falling?), root-motion extraction |
| 3 | Selection | Did Motion Matching / chooser pick the intended family and clip at the intended time? | pose-search debug, selected DB/clip/time per frame |
| 4 | Source clip | Is the content itself right on its own skeleton (planted foot really still, root convention)? | clip foot world track on the source skeleton |
| 5 | Driver pose | Does the hidden driver pose match the clip + capsule (no slide relative to the world)? | driver ball/heel world track |
| 6 | Retarget | Does the visible body follow the driver without adding error (IK chain goals, proportion differences, pinned feet)? | isolated retarget of the same frames (retarget only) |
| 7 | Contact plan / post-retarget correction | Do contact curves / hand/foot IK hold the contact they should, and release when they should? | contact curves vs measured contact; plant window vs release |
| 8 | Foot placement / IK / physics blend | Does the final IK or physics layer move a correct contact (double compensation, wrong space, one-frame lag)? | visible ball world track before/after the node |
| 9 | Visible mesh / tick order | Is the visible body evaluated in the same frame as the capsule (late by a frame)? | frame-id alignment, variable-dt run |
| 10 | Camera / presentation | Does the camera create an apparent slide (lag, framing)? | world track vs screen track |
A slide only on the visible body with a planted driver starts at stage 6 at the earliest; still prove stages 5 and 9 are clean before claiming retarget.

## Camera
Input/look -> follow target -> state/director -> modifiers (Black Eye, shakes) -> collision -> final view. Log every writer of the view per frame; the first writer whose output deviates owns the defect (single owner `AC_Sph_Camera`).

## Physics reaction
Event detection (real contact vs authored speed change) -> severity decision (capture point, impulse budget) -> capsule response (mode!) -> body response (strengths, motors) -> ownership of position during ragdoll/get-up -> exit sync (capsule, mesh, collision, input, camera).

## Blueprint / C++
Input data -> first node/function where the value is wrong (breakpoints, watch values, tagged prints) -> its caller chain upward to the source of the bad value. Fix at the source; add a guard at the boundary only after the source is fixed.

## Performance
Baseline capture (same map, camera, settings, achieved frame time) -> bisect by toggling systems/CVars or comparing checkpoints -> the first toggle that restores the baseline names the owner. Measure first, then change.

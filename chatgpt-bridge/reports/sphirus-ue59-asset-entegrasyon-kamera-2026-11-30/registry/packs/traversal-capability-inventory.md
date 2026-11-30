# Traversal capability inventory — Ultimate Traversal + Parkour Animation Set Vol 2 (2026-11-30)

Source of names: file lists of `/Game/UltimateTraversals` (890 files; 880 animation-side assets, many duplicated as
`InPlace_Version` / `_InPlaceRoot`) and `/Game/ParkourAnimationSet_Vol2` (210 files, ~65 animations), raw list in
`../research/anim_pack_filelist_20261130.txt`. Both packs are UE5 Manny skeleton (own copy of SK_Mannequin inside each pack);
the Sphirus driver needs the proven route `RTG_UE5_to_UEFN` (`Tools/UE59_20261129/w_unarmed19.py` recipe: batch retarget,
root motion restored from the source root, ik_foot baked = foot).

"Sphirus now" = state of `BP_HybridA_Player` / `ABP_Sph_Body_GASP` from the round 19-26 notes (2026-11-29/30), to be re-verified
in the editor before any change. Realism column = choice among variants in the packs (see selection rule at the end).

Legend Sphirus now: YES = exists and plays, PART = exists with known defects, NO = not present.
Plan: KEEP (existing is better), REPLACE (better source here), ADD (new ability), REJECT (arcade / not this character), LATER.

## Ultimate Traversal (UT) 1.3 / 2.0 / 2.1 / 2.2

| Category (count) | Physical ability | Sphirus now | Best realistic variant here | Plan |
|---|---|---|---|---|
| Ledge hang (Ledge 11) | hang idle, shimmy L/R, inward/outward corners, hang -> 4-limb wall hold | PART (Unarmed hang set: catch, hang idle, 20 cm shimmy, push-up climb; hands ~17 cm inside wall; no corners) | `Ledge_Climb_Left/Right` (root motion) + `InwardCorner/OutwardCorner_*` | ADD corners; compare shimmy cadence with Unarmed `hang_idle_passing_*` |
| Ledge drop-to-hang (2.2) | standing at an edge -> lower into hang (normal, quick) | PART (Unarmed "lower down from a top") | `Ledge_Climb_Standing_To_HangingIdle` (normal, not Quick) | ADD controlled drop-to-hang |
| Wall climb (Wall 42) | free climbing a climbable wall with 4 limbs: up/down/left/right/diagonals, half steps, corners, look L/R, start from standing/running, end to standing, death fall | NO (only ledge hang) | full set incl. `HalfDistance` steps (smaller, effortful) | ADD as a gated surface type (only on tagged climbable walls); death fall REJECT for now |
| Cliff climb (Climb 31) | leaps between holds (up/left/right/behind), leap-up fail, grip slip L/R (start/loop/end), recover hold, squat on narrow edge, end to cliff top | NO | `Climb_Leap_Up_Fail`, `GripSlip_*`, `ReleaseGrip_Recover_Hold`, `BackIntoCliff_Recover_Hold` = failure & recovery content | ADD failure/grip-loss states with the wall climb |
| Ledge walk (LedgeWalk 32) | side-step along a narrow ledge facing the wall, standing and crouched, start/loop/end/cancel, inside/outward 90 deg corners | NO | all, crouched variant for low clearance | ADD (narrow ledge) |
| Narrow space (6) | side-step through a narrow gap (loop, backward, start/end/cancel) | PART (corridor arm protection only) | `NarrowSpace_SideStep_*` | ADD squeeze state, driven by measured gap width |
| Duck under (2.0, 6) | crouch-walk under a low obstacle (start, fwd/back loop, idle, end) | PART (crouch exists) | `UTA2_DuckUnderPass*` | ADD as a contextual crouch entry (low beam) |
| Balance beam (11) | walk on a beam fwd/back, idle, turn 180, start/end | NO | normal loop, NOT `LoopFast`/`Run` | ADD balance state (narrow support) |
| Fence (9) | 91 cm jump-over, cat jump, sit-spin, 130 cm run jump-over, 345 cm climb-over (normal / sit-spin / simpler), 91 cm -> wall climb hang | PART (vault/mantle by height: MantleStep 30-80, JumpUp 80-140, MantleClimb 140-215) | `Fence_345cm_ClimbOver_Normal` (effortful), `Fence_91cm_JumpOver` (not CatJump/SitSpin) | ADD high fence climb-over; KEEP existing low mantles until compared |
| Platform (10) | 170 cm climb-over from run, jump across gap (pre-jump, air loop, landing, post landing), step across, ledge grab from falling (2 variants) | PART (air ledge catch fixed round 19) | `Platform_JumpAcross_*` (phased, lets distance/height drive), `LedgeGrabClimbOver_fromFalling` | ADD gap jump with measured take-off; ADD falling ledge grab content |
| Ladder (10) | up/down loops, start, idle, cancel, end to platform, slide down | PART (Unarmed ladder set + attic ladder interaction) | compare with Unarmed set | LATER (compare), slide-down REJECT for now |
| Pole (6) | enter/idle/up/down/slide/exit | NO | — | LATER (no poles in the world) |
| Bar swing (19) | hanging on a bar, kip-up, swing jump | NO | — | REJECT (gymnastic, no bars in the world) |
| Hole (4) | jump down into a hole (start, fall loop, end) | PART (drops / physics fall) | `Hole_JumpDown_*` | LATER (attic hatch / cellar) |
| Door/Gate/Window/Cabinet (10) | door kick, gate lift / side slide, window break / climb-through / jump-through, tilted cabinet lift | PART (door interaction exists, suspended by user) | `Window_ClimbThrough`, `Gate_SideSlide_Open`, `Gate_LiftUp` | ADD window climb-through; door kick / glass REJECT (tone) |
| Slide (17) | 45 deg slope slide standing/sitting, floor slide | NO | `Slide_45Degree_Slope_Sitting_*` | ADD slope slide on steep loose ground (forest embankment) |
| Single-leg jumps (12) | hopping on one leg (hopscotch) | NO | — | REJECT (no gameplay use) |
| Movement (74) | locomotion 8-way walk/run, stops, turns, jump run-to-run, landing roll to run, dive roll, lazy vault L/R, quick drop down from run, knee slide, slide, wall run L/R, flips, cartwheels, frog jump | YES/PART (locomotion by GASP+Relaxed, own vault) | `LazyVault_*`, `QuickDropDownBelow_fromRunToRun`, `Jump_fromRun_toRun` | Locomotion: KEEP GASP/Relaxed; flips/cartwheels/backhandspring/knee slide REJECT (arcade); wall run REJECT (superhuman); lazy vault + quick drop ADD candidates |
| Zip line (4) | — | NO | — | REJECT |
| UT 2.0 locomotion (78) | 8-way walk/run/run-faster, starts/stops/pivots 90/180, step up 100 cm (root Z follow), shove away, hurdle 106 cm, jump down + hero landing, aim space, door open walk-through, duck under | YES (GASP locomotion) | `StepUpToPlatform100cm*`, `RunForwardShoveAway`, `DoorOpenWalkThrough`, `RunForwardTicTacLeft/RightWall` | ADD step-up 100 cm; ADD tic-tac (wall push-off redirect); hero landing REJECT |
| UT 2.1 paired (7) | help each other up a ledge, boost, pull up | NO | — | LATER (no companion) |
| UT 2.2 (25) | crawl 4-dir + turns + transitions, sneak 8-dir + turns + transitions, fence -> wall-climb drop to hang | PART (Unarmed crawl set; no 8-way sneak) | `Traversal_Sneak_*` set, `Standing/Sneak/Crawl` transitions | ADD sneak as stealth gait candidate (compare with Girl Walk&Run `AS_Walk_Stealth`) |

## Parkour Animation Set Vol 2 (PAS2)

| Group | Physical ability | Sphirus now | Realistic choice | Plan |
|---|---|---|---|---|
| Base | sprint loop, sprint->bound->sprint, front roll sprint->sprint (normal/faster), running slide (start/loop/end/full x3), midair fall variants (low vel, high fwd vel, flail), face-down get up | PART (landing tiers; roll retired as too athletic) | `Midair_LowVel`, `Midair_FallingDownHighForwardVel`, `Midair_Flail` (loss of control), `FaceDown2GetUp`; `RunningSlide_Full_Sprint2Sprint_Slower` | ADD air states by vertical/forward speed; bound REJECT |
| Drop | running drop 1 m (to idle / to sprint), 3 m (to idle), hard landing front roll, standing drop 3 m, dive roll to fall forward, roof leap to flail, midair -> face-down fall | PART (OnLanded tiers: stumble <700, heavy <900, physics fall >~4 m) | `RunningDrop_1m_Sprint2Idle`, `RunningDrop_3m_Sprint2Idle`, `StandingDrop_3m_Idle2Idle`, `Fall_MidairFallingForward2Facedown` | ADD: drop clips chosen by measured drop height + approach speed (absorb + recover), replaces generic heavy landing for these heights |
| Ledge | braced hang loop / jump L/R / mantle, braced hang STRUGGLE loop + struggle mantle, freehang struggle loop + mantle, hit wall midair -> freehang, midair flail ribcrusher -> freehang, barely-made-it midair landing (+ mantle to idle), drop down to braced hang | PART (Unarmed push_up climb, catch) | `BracedHang_Struggle_Mantle` and `BarelyMadeIt_*` = effortful climb with real arm/leg load; `HitWall_Midair2Freehang` for late catches | ADD: effort-graded climb (struggle variant when fatigue/approach is poor, normal mantle otherwise) |
| Vault | pencil-roll low mantle, gate vault high, hood slide, roll vault walk->walk, window vault idle->idle & sprint->sprint | PART (own mantles) | `VaultLow_WindowVault_Idle2Idle` (controlled), `VaultLow_RollVault_Walk2Walk` | ADD window vault; hood slide / pencil roll REJECT (stunt) |
| Wall | double tic-tac: plant, plant->forward leap high, plant->ledge grab, plant->reverse vault; wall slide (midair->slide, loop, slide->landing, full, slower) | PART (wall steps from run-up: 1 step -> catch) | `DoubleTicTac_Plant2LedgeGrab` (wall-to-wall to reach a ledge), `WallSlide_*_Slower` (controlled descent) | ADD wall-to-wall push (tic-tac) between two close walls (<= ~250 cm gap) with ledge grab; reverse vault REJECT |
| WindowDoor | jump through low window/door, jump through window (success, fail step-back, fail fall down, fall on face) | NO | `JumpThroughWindow_Fail_Stepback2Idle` (refusal), `JumpThroughLowWindowOrDoor` | ADD with window traversal; fails used when approach speed/angle is bad |

## Selection rule (realism first)

1. Prefer the variant whose contact and effort read human: hands load before the body rises, feet search for support, the pelvis
   clears the obstacle late, weight transfers to the top surface before standing (`BracedHang_Struggle_Mantle`, `BarelyMadeIt`,
   `Fence_345cm_ClimbOver_Normal`, `HalfDistance` wall steps) over fast/acrobatic ones (`Quick`, `Fast`, `SitSpin`, flips, wall run).
2. Never make a variant "realistic" by slowing it; choose by content, then let distance/height/approach speed pick the clip and warp
   only within physical limits (Motion Warping on the contact phases).
3. All source clips stay in the vendor folders (classified here); only the chosen ones get project copies on the driver skeleton
   (`/Game/Sphirus/Player/Anim/Traversal/...`).
4. Abilities are gated by physics: reach height (hands ~ 200-215 cm standing, +run-up), gap width, surface tag (climbable), stamina /
   effort; a failed condition plays a refusal / fail clip, not a success.

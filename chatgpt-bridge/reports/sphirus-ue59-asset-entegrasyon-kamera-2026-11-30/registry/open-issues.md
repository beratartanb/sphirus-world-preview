# SPHIRUS — permanent open-issue list (character motion first)

Rule (user brief 2026-12-01, "Zorunlu kalite düzeltmesi"): an item leaves this list only when the motion was looked at start to end and the
defect is gone on screen. A better number is not a fix. Status words: OPEN, IN WORK, TECH (measured, not yet looked at / not user-accepted),
VISUAL (looked at by the agent, start to end), ACCEPTED (user), BLOCKED (with the block, the tried alternatives and the needed solution).
Per-motion acceptance: `Docs/AssetRegistry/motion-acceptance.md`. Update both files in the same task that changes a state.

Order of work (do not start a later block while an earlier one is not reliable):
1. Foundation: source clip -> driver skeleton -> retarget -> visible body, with every custom layer off, proven per stage.
2. The 72 lab moves: geometry from the clip's real contacts, each move looked at start to end, acceptance table.
3. EnviroSense general surfaces + house map use.
4. Black Eye Organic Cinematic Camera Director: remaining features, verified in play.

## A. Foundation (retarget / contact)

State 2026-12-01 (end of the foundation pass, everything saved: manifests ctclips1-7, ctabp, ctpawn, ctzone). Numbers: sweep n8 against the previous system (s4), 72 zones.

| # | Item | Status | Notes |
|---|---|---|---|
| A1 | Isolated retarget test (source / current retarget / pure FK / scaled source), all layers off | DONE (TECH) | `iso_make.txt`, `iso_sum.py`; proof in CHANGELOG FOUNDATION 1 |
| A2 | Feet pinned to the driver in every frame (knee / hip distortion from the retarget alone) | FIXED AT THE SOURCE (TECH) | contact plan: free leg = source angles. Free-limb error p95 > 20 deg: 72 -> 1 zones (elbow), 4 -> 1 (knee) |
| A3 | Hand-supported poses: hands pulled to the driver instead of the body hanging from them | FIXED (TECH) | body shift from the support contacts + closed-loop hands. Hand > 3 cm off its hold: 39 -> 5 zones; hand extra slide > 3 cm: 13 -> 5 |
| A4 | Self-contact (hand on thigh / shin / belly) not preserved on a body with narrower shoulders and longer thighs | OPEN | 17 zones with visible-only limb overlap 6-16 cm (capsule measure). Needs a relation-preserving arm solve (hand relative to the body part it touches) |
| A5 | Self-overlap metric uses eyeballed constant-radius capsules | OPEN | calibrate on the real body + garment meshes before A4 |
| A6 | Symptom layers (knee guard, toe push, rung snap, hand / thigh push, world hand pin) | RETIRED | `m_p17_mcp.py`. Leftover unused variables: pawn TZ_KS*, TZ_FW*, TZ_HZ*, TZ_FootWall, TZ_Snap*; ABP KneeF* / KneeA* (KneeO* still read by the locomotion foot IK, always 0) |
| A7 | Zone entry frame: foot left 20 cm behind, hand / thigh overlap | FIXED for the feet (TECH) | pawn TZ_Hard gates the locomotion world foot IK for the whole zone (`m_p18_mcp.py`): pop 17.8 -> 3.8 cm. Hand / thigh at frame 0 not re-measured |
| A8 | Four zones "end further forward" | CLOSED (not a defect) | the character leaves these zones running; the difference is the instant of the measurement |
| A9 | ABP_Sph_Body_GASP save raised a script error in the gate log | NOT SEEN this pass (WRITE_END ok) | keep watching |
| A10 | Contact legs fold more where the body shifts toward the hands: knee at contact p95 > 20 deg in 9 zones (was 2); elbow at contact > 20 deg in 23 (was 34) | OPEN | inherent trade (taller body on the driver's contacts); weights KH / KF in `contact_solve.py`; decide by eye per family |
| A11 | Planted feet are open loop (rely on the offline FK model): foot > 5 cm off in 14 zones (6 of them intended: wall feet ride with the body), extra slide > 3 cm in 3 | OPEN | closed-loop foot target like the hands |
| A12 | Foot arrives at a plant from an FK path up to 20 cm away in 0.2 s | OPEN | longer pre-plant ramp; 9 zones still show > 6 cm / frame of added motion (was 62) |
| A13 | Finger shape: per hand from the plan (hold -> grip x zone grip, flat hand on a low surface) | DONE (TECH) | `m_p19_mcp.py`; solves D3 inside zone clips. Not looked at close up |

## B. The 72 lab moves

Per-motion table: `motion-acceptance.md` (7 PASS by the agent, 28 PARTIAL, 37 FAIL; no user acceptance yet). Visual review 2026-12-01: every zone looked at start to end
on full-motion sheets (visible rows against driver rows + front camera) by independent reviewers: 24 PASS / 24 PARTIAL / 24 FAIL. In almost every FAIL the DRIVER shows
the same defect: the test geometry or the placement of the move is wrong, not the retarget.

| # | Item | Status |
|---|---|---|
| B1 | 25 zones: driver body through its prop (unchanged this pass) + reviewer findings of wrong / missing geometry: Hole (no hole), Gate_Lift / Gate_Slide / doors (no leaf), GapJump / StepAcross / DuckUnder (no gap / obstacle), BarSwing and ZipLine (bar / cable not where the hands are), TicTacVault and DoubleTicTac (no wall at the kick), windows Dive / LowDive / Fail / JumpFeet (body crosses above the opening), Fence345 x2 and Fence91_Cat (move not on the fence), WallClimb_FromRun, StepUp100, CliffClimb, Ladder_SlideDown, LedgeHang (floating lip), LedgeWalk x2 (arms / head in the wall), BalanceBeam (feet in the beam), Cabinet_Lift, RollVault, FallingLedgeGrab (no fall, no hang), Paired_PullUp / HelpEachOther (partner placement) | OPEN - rebuild each prop from the plan's contact points (`plan/<clip>.json` plants) and the body sweep; this is the next block of work |
| B2 | 12 zones: feet 7-26 cm inside a prop | OPEN (same work as B1) |
| B3 | 17 zones: visible-only limb overlap 6-16 cm | OPEN (A4 / A5) |
| B4 | Every zone looked at start to end | DONE once (sheets `Saved/UE59Work/anat/sheet/v3/review`); repeat after B1 |
| B5 | Lips added under hands read as small blocks (LedgeHang: "floating block") | OPEN (remove with B1) |
| B6 | Wall climb feet | CHANGED: wall / pole feet ride with the body along the surface (WALLF) - look again after B1 |
| B7 | Freehang loop -> mantle: leg pose 37 cm apart | OPEN |
| B8 | 11 chain joins with a real 15-39 cm pose gap | OPEN |
| B9 | Repeat each move from other directions / speeds / back to back | OPEN (not started) |
| B10 | 20 zones end in a run / stop stance, not a stand (clip exits moving; driver too) | OPEN - an exit into locomotion is correct, a frozen stance is not; needs a look at real speed, not sheets |
| B11 | Review limits: front camera behind the wall in WallClimb, WallRun, LedgeWalk x2, Ladder_Up, NarrowSpace; window verdicts inferred from height, not seen | OPEN - per-zone camera table in `sheet_zone.txt` |
| B12 | Window_LowDive plays the same as Window_Dive | OPEN |

## C. Tests not repeated

| # | Item | Status |
|---|---|---|
| C1 | 30 / 60 / 120 FPS with the current player | OPEN |
| C2 | House map long course | OPEN |
| C3 | Packaged build: frame time with the editor closed; no input can be driven in the package | OPEN |

## D. EnviroSense

| # | Item | Status |
|---|---|---|
| D1 | Generic "sensable surface" block does not trigger from 40 cm (rail and button work) | OPEN |
| D2 | No sensable object in the house map | OPEN |
| D3 | Open-hand finger weight is one expression for both hands | FIXED inside zone clips (A13); locomotion / EnviroSense touch still one expression |

## E. Camera director (Black Eye Organic Cinematic Camera Director)

| # | Item | Status |
|---|---|---|
| E1 | Stealth / fear camera states have no gameplay trigger (hook only) | OPEN |
| E2 | House map calibration by eye | OPEN |
| E3 | Black Eye camera manager / transition lists not adopted (no Blueprint query); re-evaluate against the brief's feature list | OPEN |
| E4 | Lens / psychological layer extension | OPEN |

## F. Other

| # | Item | Status |
|---|---|---|
| F1 | Landing trunk softener (LD) moves the visible hands 20-50 cm from the driver on landings: user visual decision | OPEN |
| F2 | High-ledge grab jump is not a separate ability | OPEN |
| F3 | No traversal markers outside the lab (house map has trace-based vault / mantle only) | OPEN |
| F4 | UT Sneak family kept as a "stealth" style, not bound to a game state | OPEN |

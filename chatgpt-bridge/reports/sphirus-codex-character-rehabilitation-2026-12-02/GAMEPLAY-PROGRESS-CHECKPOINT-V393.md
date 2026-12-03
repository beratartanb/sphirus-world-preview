# SPHIRUS — V393: sustained sliding, false trips and animation ownership

2026-12-03. Active project: `C:/Users/berat/Documents/Unreal Projects/sphirus_UE59`, UE 5.9.0-60738873. **all six phases are OPEN**. This checkpoint adds a saved, isolated sensing correction and a tested existing-asset alternative. It does not accept the entire slide or claim the user's exact W-held physical-fall case is solved. No production promotion.

## Concrete finding and implementation

`BP_HybridA_Player.GR_Contact` traced for low obstacles at actor-center Z minus 70 cm. Crouching changes capsule half-height from 86 to 60 cm while preserving the capsule bottom. The unchanged ray then starts **7.85 cm inside the flat diagnostic floor**. The trace returns a start-penetrating hit at distance zero; CT treats the floor as a trip obstacle. After its 2.2-second stagger state expires, it can trigger again.

CT starts root-motion-enabled `M_Neutral_Jump_F_Land_Stumble_Lfoot/Rfoot` dynamic montages. The ongoing root motion owns horizontal translation: installed UE5.9 `CharacterMovementComponent.cpp`, lines 5732–5739, skips ordinary `CalcVelocity` while animation root motion is present, then applies root-motion velocity. Increasing ordinary friction would therefore conceal the wrong owner rather than repair the trigger. The current slide guard already sets calculated acceleration to zero; no duplicate acceleration patch was added.

V381 creates only `/Game/Sphirus/Test/CodexRehab_20261201/Physics/BP_RehabSlide`, a true HybridA child. Default-OFF `RehabFootRelativeTrip` changes only the low trip ray's two endpoints to **capsule bottom +16 cm**. At standing half-height86 this is exactly the existing ray height. Its OFF branch calls the original parent once. The ON branch retains the other current contact, sensing and reaction logic. No body, skeleton, animation, force, movement-mode or production Blueprint change was made. Manifest: `slide_foot_ray_v381.json`; implementation/readback: `create_slide_probe_v381.py`, `slide-foot-ray-v381.dsl`.

## Discriminating input tests

Real console-injected sprint input followed by C; no forced slide/ragdoll state. Flat existing lab floor. Unlike the first short test, V382b–V385 have **no timed uncrouch or input release that could terminate the defect artificially**. Each records480 samples over16s at approximately30 actual FPS, clean runtime log and cleanup.

| Case | Result |
|---|---|
| V382b, correction OFF, W released at2.25s | Seven false CT trips; seven root-motion stumble montages. Travels48.85m after the release time and remains at342.57cm/s at16.03s, still crouched. Diagnostic ray reports the floor with `bStartPenetrating=True`. Sustained self-retriggering reproduced. |
| V383, correction ON, same release | Zero false trips/montages. Ray18.15cm above actual floor. Stops by4.163s;5.18m travel after2.25s, then remains stopped through16s. |
| V384, ON, W held | Zero trips/montages. Slide ends; ordinary crouched locomotion settles at165cm/s. Continued intentional walking is not counted as persistent sliding. |
| V385, ON, W released and S held | Zero trips/montages. Momentum decays and motion reverses; final velocity−140cm/s, ordinary crouched locomotion. |
| V386 ON / V387 OFF, actual24cm obstacle at jog415 | Both detect one real trip, same CT states in every corresponding sample; maximum capsule-position difference0.046cm. Both end Walking, unlocked and stopped. This proves preservation of that obstacle response, not that its authored stumble is physically natural. |

Source: `slide-owner-results-v388.json`, complete `player-pose-isolated-vNNN-crouch-slide.json`, retained native videos. The floor and runtime obstacle can both be named `StaticMeshActor_0` in different levels: evidence uses full diagnostic hit paths and fixture manifests, not short names alone.

**Correction to V380:** its rejection was premature. V378's C press at8.4s explicitly uncrouched the pawn and hid sustained retriggering. Preserve V380 as superseded evidence; do not reuse its conclusion. V382's first attempt is INVALID: a diagnostic missed ray returned None, and the harness attempted `export_text`; it auto-ended with clean cleanup. V382b is the corrected, separate valid run. A post-save console-summary exception in V388 did not invalidate the written analysis; the output was read back and the summary filter repaired.

This establishes one concrete sustained-drift mechanism. It does **not** establish that every W-held fall reported by the user has this trigger. W input can cut the CT montage after its lock window, so releasing W exposes this particular loop more strongly. Earlier FL-ragdoll and FloorSlide-chain tests remain distinct. Exact reported action/scene clarification is pending; continue independent work meanwhile.

## A separate visible failure: repeated entry poses

Removing false CT events exposed the actual package-slide selection. `PSD_Sph_X_Slides` combines UT and Parkour starts/loops; several distinct native slide and exit contexts are remapped into two shared package databases. In V383 the selected0.667s `SphT_Movement_Run_n_Slide_Start` repeatedly resets from0.367s to0 at approximately2.463,2.863 and3.263s. Side native frames visibly repeat running entry poses instead of progressing into a supported slide. This is animation selection/segmentation evidence; do not blame small retarget-angle differences or the purchased source motion itself.

V389–V391 compare the **existing original eight GASP slide/exit databases** by restoring their own mappings on the isolated pawn's actual AnimInstance. No database/schema/clip mutation or asset purchase. Each mapping is asserted every recorded frame and restored at cleanup. V389 is first use; V390 is the warm repeat. Both advance continuously through `M_Relaxed_Slide_FootOut_Into_Sprint_Lfoot` and then a crouch stop, without entry restarts or false trips.

| Mapping / run | Actual simulation FPS | Entry time resets | Stop time |
|---|---:|---:|---:|
| Package, V383 |29.997|3|4.163s|
| Original GASP, V389 first use |30.000|0|3.895s|
| Original GASP, V390 repeat |29.994|0|3.869s|
| Original GASP, V391, cap60 |42.738|0|3.900s|
| Package, V392, cap60 |43.001|3|4.124s|

These are actual render-driven simulation samples, not fixed-step60FPS claims. V391's full recording achieved41.11FPS; V39242.92FPS. Zero encoder drops. The source alternatives had no ignored-input samples, no unexpected montages, clean logs and cleanup. Evidence: `slide-source-results-v393.json` and full matching recordings. The sensing fix is ON in all these source comparisons.

## Acceptance and next decision

Technical: isolated false-trip correction and finite coasting PASS for the listed cases. Existing GASP segmentation is a better candidate than repeatedly tuning the mixed package entry selection. Keep both results reproducible.

Visual: selected consecutive native-rate frames were inspected for V377, V383, V389 and the V390 slide-to-crouch transition. The repeated entry failure is visible; GASP visibly reaches a continuous slide and exit. **Full slide acceptance remains REVIEW_REQUIRED**: surface support/weight, visible body contact, full-speed player-camera playback and real-world transitions are not established. Bone height is not skin-ground clearance. No claim of full-speed playback review, whole-motion visual PASS or user acceptance.

User: PENDING. Do not promote the full slide based only on the tables. Next: retain the precise sensing repair; separate its promotion gate from the animation alternative, inspect actual surface support and game-camera input transition, and test sloped/uneven ground and repeated crouch transitions. The ray16cm above the capsule bottom is a low-obstacle detector, not proof of detecting every small stone or an anatomical support solver. Small-event balance, protective hands and natural recovery still need implementation.

Independent work remains scheduled: standing catch/mantle contact transfer, ladder contact/exit, physical reactions and pose-based recovery, camera real-world occlusion/control, and EnviroSense right-hand/real-surface contacts. Preserve V353 physics/hand work, V358 per-hand contact ownership and V376 camera fixes. Do not spend the next pass on inconsequential1–2degree joint deltas or retiming the already-failed fixed-wrist mantle approach.

## Safety and evidence

`checkpoint-hashes-v393.json` verifies all protected Content files from V376 unchanged, including production and prior isolated retarget/traversal/physics/Enviro/camera gains. Only the new isolated BP_RehabSlide was created; its feature default remains false. `sphirus.uproject` unchanged. Editor audit: no PIE, no dirty content/maps; test60FPS console cap restored to the pre-experiment30FPS value. No changes to saves, identity, world, vendor files, MCP connections or Bridge latest.

Local tools and evidence are retained under `Tools/CodexRehab_20261201`, `Saved/CodexRehab_20261201` and `Docs/CharacterRehab_20261201`. Report publication contains only this original Markdown. Third-party assets and videos remain local. All six phases remain OPEN; this is a verified incremental implementation checkpoint, not completed character rehabilitation.

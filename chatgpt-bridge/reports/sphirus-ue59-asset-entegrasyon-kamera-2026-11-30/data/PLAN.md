# SPHIRUS full traversal replacement — PLAN / PROGRESS (started 2026-12-01)

User 2026-12-01: "Bu projeler hangi özelliklere sahipse hepsini, demo oynanışında olan her özelliği karakterimize geçir; dünyanın altındaki
deneme alanında deneme bölgelerini bırak. Bu hareketlerin hepsinde kendi hareketlerimizi sil ve oralardan çek (zıplama, çömelme, kayma dahil).
2-3 şey ekleyip durma." Earlier: "bizimkileri iptal et, yenilerini kendi mantıkları ile geçir, karıştırma, denediklerimizi sil".

Facts: packs ship NO gameplay logic (anims + presentation maps only). No test area existed under the house world (only day-system props at z -2500)
-> create sublevel L_Sph_TraversalLab under the house world (z -20000), one zone per ability.

Owners: vault/mantle/climb = AC_Sph_Traversal (GASP contract) via pawn GR_TravTry; locomotion-state anims (jump/fall/land/crouch/slide) = MM DB
remap CM_Keys/CM_Vals (ABP_Sph_GASP) + pawn GR_NormVals/GR_TempoVals (edit together); zone actions (ladder, pole, beam, ledge walk, narrow, zip,
bar, window, door, gate, hole, slope slide, duck-under, crawl tunnel) = new zone-sequence system (one owner, data rows per zone kind).

| # | Feature | Source clips | Route | Status |
|---|---|---|---|---|
| 0 | Retarget all UT (non-InPlace) + PAS2 clips to UEFN | rt_pack.py | content | DONE (PAS2 64, UT 406) |
| 1 | Vault / step-up / climb 170 | PAS2 window vault, UT step-up, UT 170 | AC_Sph_Traversal | DONE phase 1 (PIE 6/6) |
| 2 | Jump / fall / land (replace GASP+ours) | UT Jump_*, Landing_Roll, PAS2 Midair/Drops | DB remap | DONE (X_Jumps/Lands_Light/Lands_Heavy; PIE) |
| 3 | Crouch (replace) | UT 2.2 Sneak 8-way + turns | DB remap | DONE (X_Crouch_*; speed 150 = analog min, clip 131) |
| 4 | Slide (replace) | UT Run_n_Slide, PAS2 RunningSlide | DB remap + CMC slide (m_s01) | DONE (sprint slide 1.8 s) |
| 5 | Ledge hang: catch, idle, shimmy, corners, climb up (normal/struggle), drop to hang, leaps, grip slip, fail | UT Ledge/Climb, PAS2 hang | lab zones | DONE: input-driven grid zones (UT ledge hang, PAS2 braced hang, wall climb, ladder, pole) + scripted chains |
| 6 | Wall climb 4-limb | UT Wall | zone/hang | DONE as lab zone (scripted chain, PIE 69/69 TECH-PASS) |
| 7 | Ledge walk | UT LedgeWalk | zone | DONE as lab zone (scripted chain, PIE 69/69 TECH-PASS) |
| 8 | Narrow side step | UT NarrowSpace | zone | DONE as lab zone (scripted chain, PIE 69/69 TECH-PASS) |
| 9 | Balance beam | UT BalanceBeam | zone | DONE as lab zone (scripted chain, PIE 69/69 TECH-PASS) |
| 10 | Ladder | UT Ladder | zone | DONE as lab zone (scripted chain, PIE 69/69 TECH-PASS) |
| 11 | Pole | UT Pole | zone | DONE as lab zone (scripted chain, PIE 69/69 TECH-PASS) |
| 12 | Bar swing | UT BarSwing | zone | DONE as lab zone (scripted chain, PIE 69/69 TECH-PASS) |
| 13 | Zip line | UT ZipLine | zone | DONE as lab zone (scripted chain, PIE 69/69 TECH-PASS) |
| 14 | Hole jump down | UT Hole | zone | DONE as lab zone (scripted chain, PIE 69/69 TECH-PASS) |
| 15 | Slope slide | UT Slide 45 | zone | DONE as lab zone (scripted chain, PIE 69/69 TECH-PASS) |
| 16 | Platform gap jump + ledge grab from falling | UT Platform | traversal | DONE as lab zone (scripted chain, PIE 69/69 TECH-PASS) |
| 17 | Fence variants (91/130/345, cat, sit-spin), lazy vault, hurdle 106 | UT | AC_Sph_Traversal | DONE as lab zone (scripted chain, PIE 69/69 TECH-PASS) |
| 18 | Window / door / gate / cabinet | UT + PAS2 WindowDoor | zone | DONE as lab zone (scripted chain, PIE 69/69 TECH-PASS) |
| 19 | Duck under, shove away, door walk-through, step up, tic-tac | UT 2.0, PAS2 Wall | zone / traversal | DONE as lab zone (scripted chain, PIE 69/69 TECH-PASS) |
| 20 | Crawl + sneak transitions | UT 2.2 | crouch/zone | DONE as lab zone (scripted chain, PIE 69/69 TECH-PASS) |
| 21 | Movement extras (rolls, flips, cartwheels, frog jump, knee slide, wall run, backhandspring, single-leg hops) | UT Movement | input actions | DONE as lab zone (scripted chain, PIE 69/69 TECH-PASS) |
| 22 | PAS2 wall slide, bound, roof leap, window fails, freehang struggle, hit-wall freehang, barely-made-it | PAS2 | hang/air | DONE as lab zone (scripted chain, PIE 69/69 TECH-PASS) |
| 23 | Paired help-up (2 actors) | UT 2.1 | zone partner (mannequin) | DONE (3 paired zones) |
| 24 | Remove dormant old code (LG/WR/TA/HC/CT_Over) | — | pawn DSL | DONE: 27 statements deleted (fresh-editor whole read works; OOM only after PIE). FL/IMP physical reactions kept |
| 25 | Test lab sublevel under the house world | — | map | DONE: L_Sph_TraversalLab z -20000 streamed under L_GR_SphirusHouse; L_Sph_TraversalLab_Play standalone |


Zone = BP_Sph_TravZone (Steps montage chain AM_Z_*, Radius, ZoneName); spec Tools/AssetIntake_20261130/zone_spec.py; builders zone_build.py, lab_build.py.
Reach the lab from the house: console `BugItGo -800 0 -19880` (dev builds), or open L_Sph_TraversalLab_Play.

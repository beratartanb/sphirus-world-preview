# Visual review brief (read-only task)

You are an independent visual reviewer of third-person character animation. You only LOOK at images and write one JSON file. Do not edit, move or
delete anything else, do not run any program that changes files, do not open the Unreal editor.

Folder: `C:\Users\berat\Documents\Unreal Projects\sphirus_UE59\Saved\UE59Work\anat\sheet\v3\review`

For each zone name Z you are given, open with the Read tool:
- `Z_A.png` : rows alternate. Row 1 = the VISIBLE character (woman, dark top and shorts) from a side camera at up to 12 instants of the move, in
  time order (label `Z_side_NN`). Row 2 = the DRIVER mannequin (white dummy) at the SAME instants from the same camera (label `Z_drv_NN`).
  Then rows 3 / 4 continue the same way. The driver is the source animation; the visible character is retargeted from it.
- `Z_B.png` : the visible character from a front-quarter camera at up to 12 instants (label `Z_front_NN`).
If something is unclear at sheet size you may open the single frames in the parent folder
(`..\Z_side_NN.png`, `..\Z_front_NN.png`, `..\Z_drv_NN.png`, 400x500 px). The scene is rendered unlit: grey checker blocks are the test geometry.
The first instant is the idle pose before the move, the last ones the pose after it.

Judge the VISIBLE character at every instant, start to end. Report a defect only when you can actually see it. Defects to look for:
1. GEOMETRY: a hand, foot, knee, limb, head or the torso inside / through a block, wall, bar or the floor (compare with where the surface is).
2. SELF: a limb through the body or through another limb (arm inside torso or thigh, calf through thigh, hand through leg, legs crossing through).
3. HANDS / WRISTS: a wrist bent back or twisted unnaturally, a hand clearly not shaped for what it does.
4. ONE-SIDED / MISSING: a limb that does not do what the driver's limb does at the same instant (hangs dead, wrong direction), in a way that looks wrong.
5. FLOATING CONTACT: a hand or foot that should rest on a surface but hovers clearly off it, or a body that hangs / stands with a visible gap.
6. POSE: a pose that is clearly broken compared with the driver (collapsed, hyper-extended or locked-straight limb where the driver's is bent, folded torso).
7. END STATE: after the move the character does not stand normally.
8. WRONG PLACE: the move happens at an obviously wrong spot relative to the geometry (climbing air, standing beside the block it should be on).
Also note when the DRIVER itself is inside geometry (then the test geometry is wrong, say "driver too").
Do not report: the mannequin's different body shape, missing shadows, the flat unlit look, hair, slight differences of joint angle that look fine.

Verdict per zone: PASS (no defect seen at any instant), PARTIAL (minor or brief defects), FAIL (a clear, plainly visible defect of type 1, 2, 6, 7 or 8).
Be strict and concrete: name the instant label and the body part.

Write your result as UTF-8 JSON to the file you are told, exactly in this form:
{"ZoneName": {"verdict": "PASS|PARTIAL|FAIL", "issues": ["Z_side_05: left knee inside the wall block (driver too)", "..."]}, "...": {...}}
`issues` is an empty list for a PASS. One entry per defect, at most 8 per zone, most serious first. Then reply with a three-line summary.

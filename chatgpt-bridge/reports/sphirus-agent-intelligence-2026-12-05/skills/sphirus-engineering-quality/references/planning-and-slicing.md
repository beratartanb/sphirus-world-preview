# Planning and slicing (adapted from obra/superpowers writing-plans and mattpocock/skills to-tickets / wayfinder, MIT)

## Size the work first
- **One session, one owner:** a short plan in the task notes (steps with a check each) is enough.
- **Several owners or several sessions:** write a plan file under `Docs/Plans/YYYY-MM-DD-<topic>.md` (create the folder when first needed).
- **Too big and still foggy:** first resolve the open DECISIONS (one question per item, answered with evidence or by the user), only then plan the build. Doing work before the route is clear is the usual source of rework.

## Plan file header
```
# <Feature> plan
Goal: one sentence.  Owner(s): skill + live object per layer.  Spec/brief: path.
Global constraints: project invariants that apply to every step (one owner per system, gated runner, no vendor edits, NoAI ...).
Review focus: the 3-5 inputs or situations most likely to break it that no step tests yet (e.g. 180 turn at walk speed, gamepad deadzone, save/load mid-state).
Rollback: manifest/backup path per mutated asset.
```

## Vertical slices with blocking edges
- A slice cuts a narrow but COMPLETE path through every layer it needs (data -> owner logic -> animation/camera/UI -> test) and can be verified on its own in PIE. Horizontal slices ("all data assets first") cannot be verified until the end; avoid them.
- Each slice lists: what it delivers, files/assets touched (one mutating owner each), the check that proves it, the regression rows, and the slices that block it.
- Prefactor first: if the owner needs a seam before the feature fits, that seam is its own slice ("make the change easy, then make the easy change").
- Wide mechanical changes (renaming a variable used by many Blueprints, retyping a struct) use expand -> migrate in batches -> contract, each batch compiling green.

## Steps inside a slice
One action with a checkable result per step: "write the PIE check that goes red on the defect" - "run it, see red" - "make the minimal change" - "run it, see green" - "look at the frames" - "run the regression rows" - "record".

## Executing a plan
Work slice by slice; after each slice re-read the plan, update its checkboxes and evidence paths, and stop at blockers instead of improvising around them. Long tasks keep a progress section in the plan file (done / in progress / blocked / next exact step) so a fresh session or the other agent can resume without the conversation.

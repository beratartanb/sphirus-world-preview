# SPHIRUS Asset Intelligence & Capability Registry

Created 2026-11-30. Persistent, project-wide record of every owned asset pack, plugin and editor tool, what each can do,
how it is integrated and how well it is verified. It is read at the start of every SPHIRUS task (see "Mandatory use").

Files in this folder:

| File | Content |
|---|---|
| `registry.json` | Machine-readable records, one per product/tool (schema below). Source of truth. |
| `capability-map.md` | Task -> candidate assets, in priority order, with the current single owner of each system. Read this first. |
| `packs/<id>.md` | Long-form notes per product (inventory, integration route, traps, test state) when a record outgrows JSON. |
| `research/` | Dated raw scans and audits (inventory scans, vendor-source audits). Evidence, not policy. |
| `CHANGELOG.md` | Every registry change: date, what, why, who (agent/session). |

## Mandatory use (every task, every agent)

Before designing or writing anything new:

1. Open `capability-map.md`, find the task row(s). Open the `registry.json` records it names.
2. Answer, in this order, and write the answers into the task notes/report:
   1. Do we already own an asset/plugin/tool with this capability?
   2. Does it do the job at the required quality (check `verification` and `known_issues`, not the vendor description)?
   3. Is extending the existing owner better than adding something?
   4. If several candidates exist, which fits best (quality, cost, integration risk, licence)?
   5. Is custom development really needed? Say why the owned options fail.
3. Never use an asset only because it was bought. If a better existing solution is kept, record the decision and the reason
   in the record's `decisions` list.
4. Each system has ONE owner (`owner_of` in the records, `Owner` column in the map). Do not build a parallel system; extend the owner.

## Keeping it current

Update the registry in the same task that changes reality:
- new purchase / Fab download / import -> new record (status `available` until integrated);
- plugin version or engine change -> `version`, `ue_compat`, `verification` reset to `NOT_TESTED` where relevant;
- new capability discovered, integration done, defect found -> edit the record, add a CHANGELOG line;
- source project deleted after migration -> `source.location` updated, `source.deleted` date set.

Verification labels follow the project rule: `PASS` (observed now), `PARTIAL`, `FAIL`, `NOT_TESTED`. Technical pass is not
visual/game-feel acceptance: `accepted_by_user` is a separate field and only the user sets it to true.

## Licence and data rules (apply to every record)

- Purchased third-party asset files never go to a public repository, report or bridge export (only names, paths, metrics, our own
  scripts and our own captures).
- Assets marked `noai: true` (Fab "NoAI" licence flag or vendor statement) are never sent as input to a generative AI model.
  Edit them with Unreal tools (Control Rig, Animation Layer Editing, retargeting, Python on bone tracks) or DCC tools only.
- Vendor originals stay untouched; tuning happens on project-owned copies (`/Game/Sphirus/...`, `/Game/GraceRanger/...`).

## Record schema (`registry.json`)

```json
{
  "id": "ultimate-traversal",
  "name": "Ultimate Traversal Animations",
  "vendor": "...",
  "kind": "anim-pack | env-pack | plugin | tool | character | audio | vfx | framework",
  "version": "1.3 / 2.0 / 2.1 / 2.2 content",
  "ue_compat": "saved 5.8, loads in 5.9",
  "source": {"location": "...", "deleted": null},
  "project_paths": ["/Game/UltimateTraversals"],
  "owned_copies": ["/Game/Sphirus/Player/Anim/UT"],
  "status": "available | integrated | partial | disabled | rejected",
  "capabilities": ["ledge hang", "shimmy", "..."],
  "use_for": ["climb / parkour animation source"],
  "owner_of": [],
  "dependencies": ["UE5 Manny skeleton (own copy)", "RTG_UE5_to_UEFN for the driver"],
  "relations": "how it fits existing systems",
  "known_issues": ["..."],
  "performance": "...",
  "licence": {"type": "Fab Standard", "noai": null, "notes": ""},
  "alternatives": ["parkour-anim-set-v2", "unarmed-locomotion-v02"],
  "integration_method": "...",
  "verification": {"state": "NOT_TESTED", "date": "2026-11-30", "evidence": ""},
  "accepted_by_user": false,
  "decisions": [{"date": "...", "decision": "...", "reason": "..."}]
}
```

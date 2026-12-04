# 0001 Traversal contacts have one owner: the contact plan
Status: ACCEPTED   Date: 2026-12-01   Recorded by: Claude (from CHANGELOG / motion-intake-standard), decision taken in the EK11 foundation work

Hands, feet and body shift of the visible body during traversal come only from the offline contact plan (curves on the driver clip, applied after the retarget by `ABP_Sph_Body_GASP`). The pawn-side contact layers (world hand pin, knee guard, toe-to-wall push, rung snap, hand/thigh push in `BP_HybridA_Player.GR_Foot`) were retired because they fought the retarget and each other. Evidence: `Docs/AssetRegistry/CHANGELOG.md` 2026-12-01 FOUNDATION 2, `Docs/AssetRegistry/motion-intake-standard.md` section 11, `Docs/AgentKnowledge/decision-ledger-ek7-ek11.md`.
Consequence: a contact defect is fixed in the plan (or the retarget stage that feeds it), never with a new pawn layer.

---
type: epic
title: "What moves BMAD and what reads the store read v7, and the way back is proved (spec-pyforge-steward CAP-191, CAP-194, CAP-195, CAP-196, CAP-197, CAP-198 and CAP-199)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-9, STEWRD-CAP-10, STEWRD-CAP-11, STEWRD-CAP-12, STEWRD-CAP-13, STEWRD-CAP-14, STEWRD-CAP-16, STEWRD-CAP-17, STEWRD-CAP-18, STEWRD-CAP-146, STEWRD-CAP-152, STEWRD-CAP-159, STEWRD-CAP-165, STEWRD-CAP-167, STEWRD-CAP-187, STEWRD-CAP-191, STEWRD-CAP-193, STEWRD-CAP-194, STEWRD-CAP-195, STEWRD-CAP-196, STEWRD-CAP-197, STEWRD-CAP-198, STEWRD-CAP-199, STEWRD-REQ-67, STEWRD-REQ-14, STEWRD-REQ-15, STEWRD-REQ-69, STEWRD-REQ-64, STEWRD-REQ-68, STEWRD-REQ-70, STEWRD-REQ-71, STEWRD-REQ-72]
sources: []
companions: []
after: []
status: done
risk: low
---

# What moves BMAD and what reads the store read v7, and the way back is proved (spec-pyforge-steward STEWRD-CAP-191, STEWRD-CAP-194, STEWRD-CAP-195, STEWRD-CAP-196, STEWRD-CAP-197, STEWRD-CAP-198 and STEWRD-CAP-199)

## Description

Minted 2026-12-06 with Epic 164, from the same Dream entry and the same Spec pass. Epic 164 leaves a v7 install and a converted store, and steward's own duties still call the 6.x installer and read the v6 store. The upgrade duty (`upgrade.py`, 4,367 lines) wraps `bmad-method install --action update`, keeps release catalogs for four 6.x targets and re-applies edited installer-owned files by three-way merge; `prove-landed` and `estate realize` judge and target a 6.x tree; thirteen steward modules name a v6 store path or install record; atlas, mason and warden have no Epic of their own for the move (their lane of 2026-12-07 mints only each station's rewrite Epic); and the nine Frames, the capability ledger and the session hook name `SPEC.md`, memlogs and the Tier-3 feed. This Epic re-points each, adds the guard that holds the result for every lane, re-points steward's own skill and persona (Story 165.10) and the readers no other Story of the move named (Story 165.11, found by the review of the planning change), and proves the way back before the one merge. Every Story is minted `blocked` and no story spec is minted yet; the operator releases a Story and an agent never flips the key. Amended 2026-12-07 for the operator's answers (s) to (bf) of that day and the four rehearsals: every Story here reads the one real skill tree of ruling (bd), nine initiatives and prefixed ids; Story 165.12 proves that a fresh clone with an empty Tier 3 passes the gates and can dispatch, land and mark a ticket (rulings (ae) and (bf)); and Story 165.13 takes every live citation of a capability to its prefixed id (rulings (aj) and (be)). The rewrite of converted history is not in this Epic: it runs after the merge, as Epic 166.

**HARD boundaries:**
- Epic 164's boundaries hold here: the execution branch only, upstream's scripts called and never copied, no hand edit of a governed file, no staging flag, the procedure of Story 164.8, and the one bar of ruling (p), whose full gates are Story 165.9's alone.
- Steward's code reaches the store through `pyforge.core.planning_store` and `pyforge.core.ticket_tree` (marshal's Story 139.1) and never by a path it builds itself. A Story that needs them before marshal's Story lands stops. A file that must hold the store's path as data (a workflow's path filter, an ignore file, a roster glob, a Frame's line, a ledger row's `path`) cannot call them, and is a named exemption of marshal's guard on the store's literals or is derived from the resolver by a test.
- No capability is minted or amended on atlas's, mason's or warden's Spec. A change to their files is a `Surface reconcile` line that names the Spec's slug, on that Spec's memlog while one exists and on its initiative ticket's memlog once Story 164.4 has folded it (operator ruling 2026-12-07 (ak): 'Line on the initiative memlog (Recommended)'), and their suites pass in their own environments.
- A change to `session_denials` or a `trigger` text is a governance act landed with its matcher and its tests. No denial is removed without the rule that replaces it.
- The capability ledger's rows keep their Spec and their number, and each row id takes its Spec's prefix when Story 165.7 re-points the ledger: this plan reads operator ruling 2026-12-07 (be): 'Prefix every Spec' as covering the ledger's row ids, which is a reading and not the ruling's text. The move re-modes none of the rows it found and adds one, that of `daf:ACCEL-CAP-1`, in Story 164.4 (operator ruling 2026-12-10 (bn): 'Add a row at the move (Recommended)'), and the ten rows of this plan (the nine of 2026-12-06 and the one Epic 166 carries) move by `modes.md` rule 7 as their Stories are built (operator ruling 2026-12-06 (l)). Nothing is written to B, and its pin does not move in the move: B re-pins after the merge, on the operator's word (operator ruling 2026-12-07 (az): 'After the merge, on your word (Recommended)', a provisional default under ruling (u): 'Provisional default now').
- `steward estate realize --yes`, a tag, a merge to `main`, a repository setting and any write in the primary checkout are the operator's. The Tier-3 copy is taken by the operator.
- The guard of Story 165.4 lists every lane's files in its baseline at first. A lane's Story removes its own entries and never another's. The baseline is empty before the merge except entries that carry a written reason, each reviewed at Story 165.9 (Story 165.4 states the rule).
- The four governance Specs fold into `initiative-pyforge-guild` word for word in Story 164.10 (operator rulings 2026-12-07 (ah): 'Move into the store now' and (ai): 'A ninth initiative (Recommended)'). Their rule texts are still not steward's to rewrite: their owners are the guild Dreams, and the roster gives their mechanism Stories to doctor. No Story here changes a rule; a Story here re-points what reads the four folders by path, as Story 164.10 lists it.
- A Story that says a capability text is amended and rendered makes that change by the route the store has when the Story is built: before Story 164.4 folds the Spec, a decision line on the Spec's memlog and a render of `SPEC.md` under the operator's approval in session; after it, the requirement line changed through `bmad-agent-po`, its decision first in the initiative ticket's `.memlog.md` (operator ruling 2026-12-06 (n): 'Through bmad-agent-po (Recommended)'). After the fold there is no `SPEC.md` to render, so "rendered" in a Story of this Epic then means the second route.
- After Story 164.9 a skill, a persona and a station's compiled skill are real folders under `.agents/skills/` (operator ruling 2026-12-07 (bd): 'One real tree for everything'). A Story of this Epic whose surface names a `.claude/skills/` path changes the same folder under `.agents/skills/`, and leaves no real file in a harness folder.
- `built` is its own count wherever a steward duty counts or shows statuses, is never counted as done and never satisfies a prerequisite (operator ruling 2026-12-07 (aw): 'Its own count, never done (Recommended)'), and a Story whose only story spec read `superseded` is a `dropped` ticket (operator ruling 2026-12-07 (af): 'To `dropped` (Recommended)'), while a key whose superseded story spec named a successor took the successor's status in Story 164.3 (operator ruling 2026-12-10 (bm): 'Successor's status (Recommended)').
- Tier 3 stays each station's untracked `implementation-artifacts/` folder and does not move under the program folder (operator ruling 2026-12-07 (ae): 'Stays, add fresh-machine Story (Recommended)'). Story 165.12 proves that a machine with none of it can work.
- Epic 165's number is re-checked against origin/main's highest steward Epic before this block merges and before each merge of main into its branch; renumber only the lines the branch added.

## Outcome

Minted 2026-12-06 with Epic 164, from the same Dream entry and the same Spec pass.

## Requirements

- STEWRD-CAP-9: Pre-flight diff (report-only)
- STEWRD-CAP-10: Deliberate, reviewable apply
- STEWRD-CAP-11: Custom-surface reconciliation
- STEWRD-CAP-12: Downstream pin fan-out report (report-only)
- STEWRD-CAP-13: Post-apply verification gate
- STEWRD-CAP-14: Non-interactive installer drive
- STEWRD-CAP-16: Local-customization scan and re-apply
- STEWRD-CAP-17: Deliberate shim retirement (`--no-shims`)
- STEWRD-CAP-18: one-command module provisioning
- STEWRD-CAP-146: one query engine over every station's tracked ledger
- STEWRD-CAP-152: no station code assumes the `local-recipes` environment at runtime
- STEWRD-CAP-159: the preflight answers in under a minute
- STEWRD-CAP-165: the protected refs are declared once, the live rulesets are proven to match, and no session deletes what would orphan commits
- STEWRD-CAP-167: the estate's library and BMAD pins move on one policy-driven, measured, repeatable path
- STEWRD-CAP-187: nothing the estate runs invokes the `local-recipes` environment
- STEWRD-CAP-191: the installed BMAD skills are what a tracked lock says
- STEWRD-CAP-193: Skill Forge runs beside v7, and a station skill still validates
- STEWRD-CAP-194: the planning store is one tracked program tree, converted by a tracked script
- STEWRD-CAP-195: every capability keeps an id that resolves, through the fold
- STEWRD-CAP-196: a BMAD move on v7 is a change of pinned refs, judged before and after
- STEWRD-CAP-197: nothing tracked names a v6 planning path outside dated records
- STEWRD-CAP-198: the Frames, the foundry seed and the capability ledger name what the v7 store holds
- STEWRD-CAP-199: the cutover has an order, and the way back is run before it is needed
- STEWRD-REQ-67 (FR-68): Steward shall keep every station's plan and status in one tracked program tree, `_bmad-output/program-pyforge/`, converted by a tracked script. ← STEWRD-CAP-194
- STEWRD-REQ-14 (FR-14): `steward provision --list` shall enumerate every environment in pixi.toml with the features composing it, read-only. ← STEWRD-CAP-3
- STEWRD-REQ-15 (FR-15): `steward provision --verify` shall wrap the `environment.yaml` and `pixi.toml` sync-gate check and report drift. ← STEWRD-CAP-3
- STEWRD-REQ-69 (FR-70): A BMAD move on v7 shall be one reviewed change of the module set's pinned refs, judged before and after it lands. ← STEWRD-CAP-196
- STEWRD-REQ-64 (FR-65): A tracked lock shall name every installed BMAD skill, its source and its ref, the Skills CLI installing exactly that set. ← STEWRD-CAP-191
- STEWRD-REQ-68 (FR-69): Every capability shall keep an id, its Spec's prefix and number, that resolves in every form the estate cited it by before the move. ← STEWRD-CAP-195
- STEWRD-REQ-70 (FR-71): No tracked workflow, task, script, config, test, skill or persona file shall name a v6 planning path outside dated records. ← STEWRD-CAP-197
- STEWRD-REQ-71 (FR-72): The Frames, the foundry seed and the capability ledger shall name what the v7 store holds, every pointer resolving after the move. ← STEWRD-CAP-198
- STEWRD-REQ-72 (FR-73): Steward shall give the cutover one tracked runbook that orders the merge and runs the way back before it is needed. ← STEWRD-CAP-199

## Done when

- Every story of this epic is done and requirements STEWRD-CAP-9, STEWRD-CAP-10, STEWRD-CAP-11, STEWRD-CAP-12, STEWRD-CAP-13, STEWRD-CAP-14, STEWRD-CAP-16, STEWRD-CAP-17, STEWRD-CAP-18, STEWRD-CAP-146, STEWRD-CAP-152, STEWRD-CAP-159, STEWRD-CAP-165, STEWRD-CAP-167, STEWRD-CAP-187, STEWRD-CAP-191, STEWRD-CAP-193, STEWRD-CAP-194, STEWRD-CAP-195, STEWRD-CAP-196, STEWRD-CAP-197, STEWRD-CAP-198, STEWRD-CAP-199 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 165` (ledger key `epic-165`: backlog).

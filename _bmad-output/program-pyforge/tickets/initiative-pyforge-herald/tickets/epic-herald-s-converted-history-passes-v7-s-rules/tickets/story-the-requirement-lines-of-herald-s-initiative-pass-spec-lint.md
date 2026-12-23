---
id: 1
type: story
title: "the requirement lines of herald's initiative pass spec_lint.py"
parent: epic-herald-s-converted-history-passes-v7-s-rules
covers: [STEWRD-CAP-200]
okrs: []
invariants: []
created: '2026-12-19'
story: 75-1-the-requirement-lines-of-herald-s-initiative-pass-spec-lint-py
spec: spec-pyforge-herald
difficulty: 'medium'
surface: ["_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/initiative-pyforge-herald.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/tickets/epic-herald-s-converted-history-passes-v7-s-rules/epic-herald-s-converted-history-passes-v7-s-rules.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/tickets/epic-herald-s-pages-facts-and-checks-read-the-ticket/epic-herald-s-pages-facts-and-checks-read-the-ticket.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/prd-pyforge-herald-2026-08-01/prd-pyforge-herald-2026-08-01.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/architecture-pyforge-herald-2026-08-01/architecture-pyforge-herald-2026-08-01.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/tickets/epic-herald-s-converted-history-passes-v7-s-rules/tickets/tickets.toml", "_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/capabilities-pyforge-herald/capabilities-pyforge-herald.md"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/initiative-pyforge-herald.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/tickets/epic-herald-s-converted-history-passes-v7-s-rules/epic-herald-s-converted-history-passes-v7-s-rules.md
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/bmad_spec_lint/spec_lint.py
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/spec_lint.py
  - _bmad-output/projects/pyforge-doctor/CHAIN-CURRENCY-RUNBOOK.md
  - docs/dreams/pyforge-steward.md
after: []
refined: true
hitl: false
risk: low
---

# the requirement lines of herald's initiative pass spec_lint.py

## Description

Every requirement line of herald's initiative is rewritten until v7's specification linter reports nothing on the files doctor's `spec-lint` source reads for herald. The count is taken first and recorded in the plan. A line derived from the PRD becomes the one EARS clause that states its requirement (operator ruling 2026-12-18 (dl)); a capability line becomes one intent clause, its former text moved verbatim into the capabilities companion (operator ruling 2026-12-18 (dm)).

## Requirements

- **STEWRD-CAP-200 — Lint clean:** WHEN the Story is done, the specification linter shall report zero findings on each file doctor's `spec-lint` source reads for herald.
- **STEWRD-CAP-200 — Ids kept:** WHEN the build session rewrites a requirement line, the build session shall keep that line's id unchanged.
- **STEWRD-CAP-200 — Ids traced:** WHEN the Story is done, `tickets.py trace` shall declare the same set of ids for herald's initiative as before the Story.
- **STEWRD-CAP-200 — Decision first:** WHEN the build session changes a requirement line, `bmad-agent-po` shall record that line's decision in herald's `.memlog.md` before the change.
- **STEWRD-CAP-200 — Meaning kept:** WHEN the build session rewrites a requirement line, the new line shall state the capability or requirement that the old line stated.
- **STEWRD-CAP-200 — Own file:** WHEN a finding sits in another file doctor's source reads, the build session shall rewrite that line in its own file.
- **STEWRD-CAP-200 — No silencing:** WHILE the Story is built, the build session shall not baseline, exempt or silence any finding.
- **STEWRD-CAP-200 — Rewrite fails:** IF a rewrite cannot clear a finding without a change of meaning, THEN the build session shall stop, naming its file and line.
- **STEWRD-CAP-200 — Unknown source:** IF a requirement line has no definition in the PRD, THEN the build session shall stop on that line, naming its file and line.
- **STEWRD-CAP-200 — One becomes several:** IF a line cannot pass without becoming several lines, THEN the build session shall stop with a question for the operator.
- **STEWRD-CAP-200 — Start count:** WHEN the build starts, the build session shall record the starting findings by rule and by file in the plan.
- **STEWRD-CAP-200 — Before and after:** WHEN the build session changes a requirement line, the build session shall record that id's text before and after in the plan.
- **STEWRD-CAP-200 — Wording readers:** IF a test or reader depends on a line's former wording, THEN the build session shall name that test or reader in the plan.
- **STEWRD-CAP-200 — Companion kept:** WHEN a capability line becomes one intent clause, the capabilities companion shall hold its former text byte for byte under its id.
- **STEWRD-CAP-200 — Checker untouched:** WHILE the Story is built, the build session shall leave the linter's rules, its word limit and its file list unchanged.
- **STEWRD-CAP-200 — History untouched:** WHILE the Story is built, the build session shall leave each dated Dream entry and each archive copy unchanged.
- **STEWRD-CAP-200 — Code untouched:** WHILE the Story is built, the build session shall leave herald's product code, report schemas, policies and exit codes unchanged.
- **STEWRD-CAP-200 — Chain current:** WHEN new memlog decisions date herald's Spec stage after its PRD, the build session shall reconcile the PRD and architecture by the chain-currency runbook.
- **STEWRD-CAP-200 — Suites pass:** WHEN the Story is done, each of `pyforge-herald-test` and `pyforge-herald-live-test` shall exit 0 in the `pyforge-herald` environment.
- **STEWRD-CAP-200 — Batches:** IF one build cannot hold every rewrite, THEN `bmad-agent-po` shall split the remaining lines into batches, each a ticket of Epic 75.
- **STEWRD-CAP-200 — Count at the end:** WHILE a batch of this Story is open, the plan shall report herald's count as not yet zero.

## Invariants & Boundaries

- Must not change: a requirement line's id, an archive copy, a dated Dream entry, herald's code, or the rules of the linter and the trace.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| Lint clean | the files doctor's `spec-lint` source reads for herald | no finding | `uv run _bmad/method/scripts/spec_lint.py --fail-on-findings <files>` exits 0; `pixi run -e pyforge-guild spec-lint-check` shows no `pyforge-herald` warn |
| Ids kept and traced | `tickets.py trace initiative-pyforge-herald` before and after | the same declared ids | diff of the two `trace` outputs' declared ids is empty |
| Decision first | each changed requirement line | one decision entry on herald's memlog, written before the line | `git log -p` on the ticket and the memlog |
| Companion kept | each capability line's former text | byte for byte under `## <id>` in the companion | compare with `git show <base>:<ticket>` |
| Checker untouched | `_bmad/method/scripts/spec_lint.py`, doctor's source | no diff | `git diff --stat` |
| Chain current | herald's spine after the decisions | current | `pixi run -e pyforge-guild chain-currency-sweep-check` exits 0 |
| Count at the end | a batch of this Story still open | the plan names herald's count as not yet zero | read the plan |
| Evidence | the plan | starting count by rule and file; each changed id's text before and after; each wording reader | read the plan |
| Suites pass | herald's two suites | exit 0 | `pixi run -e pyforge-herald pyforge-herald-test` and `pixi run -e pyforge-herald pyforge-herald-live-test` |

Verify: `pixi run -e pyforge-guild spec-lint-check` reports no finding for `pyforge-herald`, and `pixi run -e pyforge-guild detectors-ci` exits 0.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/tickets/epic-herald-s-converted-history-passes-v7-s-rules/epic-herald-s-converted-history-passes-v7-s-rules.md, section Description (HARD boundaries)
- initiative — _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/initiative-pyforge-herald.md, section Requirements
- rulings — docs/dreams/pyforge-steward.md, entry "2026-12-18 — The operator rules that one pull request carries the released Stories and the move's open deferrals"

## Notes

- needs: steward:165.9
- needs: doctor:83.11
- Decision: 2026-12-18 — operator rulings (dl), 'Yes, PRD keeps the detail (Recommended)', and (dm), 'Companion file (Recommended)': a line derived from the PRD becomes the one EARS clause that states its requirement, its other text kept verbatim at the PRD's `FR-n`; a capability line becomes one intent clause, its former text moved verbatim to `capabilities-pyforge-herald/capabilities-pyforge-herald.md`, which the surface lists.
- Assumption: one decision entry per changed line, as the entry's verify says; the build may group lines that share one rewrite under one entry that names each id.
- Decision: 2026-12-19 — operator ruling (ed), relayed by the lead, answers the build's stop on `HERALD-REQ-49`: the line becomes one clause stating the PRD's next free id, its decision first on the memlog, and a `Dropped: HERALD-REQ-49` Notes line on the initiative records that no Story realizes it.

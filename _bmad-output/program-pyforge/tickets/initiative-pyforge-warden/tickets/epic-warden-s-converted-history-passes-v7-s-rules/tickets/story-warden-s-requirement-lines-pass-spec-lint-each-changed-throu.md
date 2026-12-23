---
id: 1
type: story
title: "warden's requirement lines pass spec lint, each changed through bmad-agent-po"
parent: epic-warden-s-converted-history-passes-v7-s-rules
covers: [STEWRD-CAP-200]
okrs: []
invariants: []
created: '2026-12-18'
story: 39-1-warden-s-requirement-lines-pass-spec-lint-each-changed-through-bmad-agent-po
spec: spec-pyforge-warden
difficulty: 'medium'
surface: ["_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/initiative-pyforge-warden.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-warden-s-converted-history-passes-v7-s-rules/epic-warden-s-converted-history-passes-v7-s-rules.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/prd-pyforge-warden-2026-07-14/prd-pyforge-warden-2026-07-14.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/architecture-pyforge-warden-2026-07-14/architecture-pyforge-warden-2026-07-14.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-warden-s-converted-history-passes-v7-s-rules/tickets/tickets.toml", "_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/capabilities-pyforge-warden/capabilities-pyforge-warden.md"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-warden/initiative-pyforge-warden.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-warden-s-converted-history-passes-v7-s-rules/epic-warden-s-converted-history-passes-v7-s-rules.md
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/bmad_spec_lint/spec_lint.py
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/spec_lint.py
  - _bmad-output/projects/pyforge-doctor/CHAIN-CURRENCY-RUNBOOK.md
  - docs/dreams/pyforge-steward.md
after: []
refined: true
hitl: false
risk: low
---

# warden's requirement lines pass spec lint, each changed through bmad-agent-po

## Description

Every requirement line of warden's initiative is rewritten until v7's specification linter reports nothing on the files doctor's `spec-lint` source reads for warden. This Story is the pilot of the history rewrite: its cost and batch size set how the other stations' rewrite Stories are planned.

## Requirements

- **STEWRD-CAP-200 — Lint clean:** WHEN the Story is done, the specification linter shall report zero findings on each file doctor's `spec-lint` source reads for warden.
- **STEWRD-CAP-200 — Ids kept:** WHEN the build session rewrites a requirement line, the build session shall keep that line's id unchanged.
- **STEWRD-CAP-200 — Ids traced:** WHEN the Story is done, `tickets.py trace` shall declare the same set of ids for warden's initiative as before the Story.
- **STEWRD-CAP-200 — Decision first:** WHEN the build session changes a requirement line, `bmad-agent-po` shall record that line's decision in warden's `.memlog.md` before the change.
- **STEWRD-CAP-200 — Meaning kept:** WHEN the build session rewrites a requirement line, the new line shall state the capability or requirement that the old line stated.
- **STEWRD-CAP-200 — Own file:** WHEN a finding sits in another file doctor's source reads, the build session shall rewrite that line in its own file.
- **STEWRD-CAP-200 — No silencing:** WHILE the Story is built, the build session shall not baseline, exempt or silence any finding.
- **STEWRD-CAP-200 — Rewrite fails:** IF a rewrite cannot clear a finding without a change of meaning, THEN the build session shall stop, naming its file and line.
- **STEWRD-CAP-200 — One becomes several:** IF a line cannot pass without becoming several lines, THEN the build session shall stop with a question for the operator.
- **STEWRD-CAP-200 — No agent:** IF the dispatched session cannot drive `bmad-agent-po`, THEN the build session shall stop with a report of that failure.
- **STEWRD-CAP-200 — Start count:** WHEN the build starts, the build session shall record the starting findings by rule and by file in the plan.
- **STEWRD-CAP-200 — Before and after:** WHEN the build session changes a requirement line, the build session shall record that id's text before and after in the plan.
- **STEWRD-CAP-200 — Wording readers:** IF a test or reader depends on a line's former wording, THEN the build session shall name that test or reader in the plan.
- **STEWRD-CAP-200 — Checker untouched:** WHILE the Story is built, the build session shall leave the linter's rules, its word limit and its file list unchanged.
- **STEWRD-CAP-200 — History untouched:** WHILE the Story is built, the build session shall leave each dated Dream entry and each archive copy unchanged.
- **STEWRD-CAP-200 — Code untouched:** WHILE the Story is built, the build session shall leave warden's product code, report schemas, policies and exit codes unchanged.
- **STEWRD-CAP-200 — Chain current:** WHEN new memlog decisions date warden's Spec stage after its PRD, the build session shall reconcile the PRD and architecture by the chain-currency runbook.
- **STEWRD-CAP-200 — Suites pass:** WHEN the Story is done, each of `pyforge-warden-test` and `pyforge-warden-live-test` shall exit 0 in the `pyforge-warden` environment.
- **STEWRD-CAP-200 — Batches:** IF one build cannot hold every rewrite, THEN `bmad-agent-po` shall split the remaining lines into batches, each a ticket of Epic 39.
- **STEWRD-CAP-200 — Count at the end:** WHILE a batch of this Story is open, the plan shall report warden's count as not yet zero.

## Invariants & Boundaries

- Must not change: a requirement line's id, an archive copy, a dated Dream entry, warden's code, or the rules of the linter and the trace.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| Lint clean | the files doctor's `spec-lint` source reads for warden | no finding | `uv run _bmad/method/scripts/spec_lint.py --fail-on-findings <files>` exits 0; `pixi run -e pyforge-guild spec-lint-check` shows no `pyforge-warden` warn |
| Ids kept and traced | `tickets.py trace initiative-pyforge-warden` before and after | the same declared ids | diff of the two `trace` outputs' declared ids is empty |
| Decision first | each changed requirement line | one decision entry on warden's memlog, written before the line | `git log -p` on the ticket and the memlog |
| Checker untouched | `_bmad/method/scripts/spec_lint.py`, doctor's source | no diff | `git diff --stat` |
| Chain current | warden's spine after the decisions | current | `pixi run -e pyforge-guild chain-currency-sweep-check` exits 0 |
| No silencing | the linter, doctor's `spec-lint` source, and any baseline or exemption list | no added entry | `git diff 572b6fed50 -- _bmad/method/scripts/spec_lint.py src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/spec_lint.py` is empty |
| Count at the end | a batch of this Story still open | the plan names warden's count as not yet zero | read the plan |
| Evidence | the plan | starting count by rule and file; each changed id's text before and after; each wording reader | read the plan |
| Suites pass | warden's two suites | exit 0 | `pixi run -e pyforge-warden pyforge-warden-test` and `pixi run -e pyforge-warden pyforge-warden-live-test` |

Verify: `pixi run -e pyforge-guild spec-lint-check` reports no finding for `pyforge-warden`, and `pixi run -e pyforge-guild detectors-ci` exits 0.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-warden-s-converted-history-passes-v7-s-rules/epic-warden-s-converted-history-passes-v7-s-rules.md, section Description (HARD boundaries)
- initiative — _bmad-output/program-pyforge/tickets/initiative-pyforge-warden/initiative-pyforge-warden.md, section Requirements
- rulings — docs/dreams/pyforge-steward.md, entry "2026-12-18 — The operator releases the 21 Stories held until the merge, and rules on the move's follow-ups"

## Notes

- needs: steward:165.9
- needs: doctor:83.11
- Decision: 2026-12-18 — operator ruling (de), 'Pilot warden first (Recommended)'. The lead reads it as: this Story is written first, dispatched with `--hold-landing`, reviewed, and merged by the operator; the other stations' rewrite Stories are planned from what it shows.
- Counted 2026-12-18 at `572b6fed50`: doctor's source reports 132 findings for warden in 2 files: 131 on the initiative ticket, one on each of its 79 requirement lines or two, and 1 on the Requirements line of Epic 39's own ticket. The PRD's 74 findings sit outside that source and outside this Story.
- Assumption: one decision entry per changed line, as the entry's verify says; the build may group lines that share one rewrite under one entry that names each id.
- Decision: 2026-12-18 — operator rulings (dl), 'Yes, PRD keeps the detail (Recommended)', and (dm), 'Companion file (Recommended)', answer the build's stop: a line derived from the PRD becomes the one EARS clause that states its requirement, its other text kept verbatim at the PRD's `FR-n`; a capability line becomes one intent clause, its former text moved verbatim to `capabilities-pyforge-warden/capabilities-pyforge-warden.md`, which the surface now lists.

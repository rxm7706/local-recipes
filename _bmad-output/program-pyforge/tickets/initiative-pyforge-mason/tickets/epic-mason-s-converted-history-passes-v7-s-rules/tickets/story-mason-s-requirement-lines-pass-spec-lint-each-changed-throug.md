---
id: 1
type: story
title: "mason's requirement lines pass spec lint, each changed through bmad-agent-po"
parent: epic-mason-s-converted-history-passes-v7-s-rules
covers: [STEWRD-CAP-200]
okrs: []
invariants: []
created: '2026-12-18'
story: 52-1-mason-s-requirement-lines-pass-spec-lint-each-changed-through-bmad-agent-po
spec: spec-pyforge-mason
difficulty: 'medium'
surface: ["_bmad-output/program-pyforge/tickets/initiative-pyforge-mason/initiative-pyforge-mason.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-mason/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-mason/capabilities-pyforge-mason/capabilities-pyforge-mason.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-mason/tickets/epic-mason-s-converted-history-passes-v7-s-rules/epic-mason-s-converted-history-passes-v7-s-rules.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-mason/tickets/epic-mason-s-cutover-seam-the-native-factory-island-b/epic-mason-s-cutover-seam-the-native-factory-island-b.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-mason/tickets/epic-twelve-recipes-lose-conda-recipe-manager-s-leake/epic-twelve-recipes-lose-conda-recipe-manager-s-leake.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-mason/prd-pyforge-mason-2026-07-25/prd-pyforge-mason-2026-07-25.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-mason/architecture-pyforge-mason-2026-07-25/architecture-pyforge-mason-2026-07-25.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-mason/tickets/epic-mason-s-converted-history-passes-v7-s-rules/tickets/tickets.toml"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/initiative-pyforge-mason.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/tickets/epic-mason-s-converted-history-passes-v7-s-rules/epic-mason-s-converted-history-passes-v7-s-rules.md
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/bmad_spec_lint/spec_lint.py
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/spec_lint.py
  - _bmad-output/projects/pyforge-doctor/CHAIN-CURRENCY-RUNBOOK.md
  - docs/dreams/pyforge-steward.md
after: []
refined: true
hitl: false
risk: low
---

# mason's requirement lines pass spec lint, each changed through bmad-agent-po

## Description

Every requirement line of mason's initiative, and each line of another ticket that doctor's `spec-lint` source reads for mason, is rewritten until v7's specification linter reports nothing on the files that source reads. A capability line becomes one intent clause and its former text moves verbatim into the initiative's capabilities companion (operator ruling 2026-12-18 (dm)); a line derived from the PRD becomes one EARS clause and the PRD keeps its detail (ruling (dl)).

## Requirements

- **STEWRD-CAP-200 — Lint clean:** WHEN the Story is done, the specification linter shall report zero findings on each file doctor's `spec-lint` source reads for mason.
- **STEWRD-CAP-200 — Ids kept:** WHEN the build session rewrites a requirement line, the build session shall keep that line's id unchanged.
- **STEWRD-CAP-200 — Ids traced:** WHEN the Story is done, `tickets.py trace` shall declare the same set of ids for mason's initiative as before the Story.
- **STEWRD-CAP-200 — Decision first:** WHEN the build session changes a requirement line, `bmad-agent-po` shall record that line's decision in mason's `.memlog.md` before the change.
- **STEWRD-CAP-200 — Meaning kept:** WHEN the build session rewrites a requirement line, the new line shall state the capability or requirement that the old line stated.
- **STEWRD-CAP-200 — Own file:** WHEN a finding sits in another file doctor's source reads, the build session shall rewrite that line in its own file.
- **STEWRD-CAP-200 — No silencing:** WHILE the Story is built, the build session shall not baseline, exempt or silence any finding.
- **STEWRD-CAP-200 — Detail kept:** WHEN a capability line becomes one clause, the build session shall move its former text unchanged into mason's capabilities companion, under that id's heading.
- **STEWRD-CAP-200 — Companion named:** WHEN the build session moves a capability's former text, that line's decision entry shall name the companion section that holds it.
- **STEWRD-CAP-200 — Rewrite fails:** IF a rewrite cannot clear a finding without a change of meaning, THEN the build session shall stop, naming its file and line.
- **STEWRD-CAP-200 — One becomes several:** IF a line cannot pass without becoming several lines, THEN the build session shall stop with a question for the operator.
- **STEWRD-CAP-200 — No agent:** IF the dispatched session cannot drive `bmad-agent-po`, THEN the build session shall stop with a report of that failure.
- **STEWRD-CAP-200 — Start count:** WHEN the build starts, the build session shall record the starting findings by rule and by file in the plan.
- **STEWRD-CAP-200 — Before and after:** WHEN the build session changes a requirement line, the build session shall record that id's text before and after in the plan.
- **STEWRD-CAP-200 — Wording readers:** IF a test or reader depends on a line's former wording, THEN the build session shall name that test or reader in the plan.
- **STEWRD-CAP-200 — Checker untouched:** WHILE the Story is built, the build session shall leave the linter's rules, its word limit and its file list unchanged.
- **STEWRD-CAP-200 — History untouched:** WHILE the Story is built, the build session shall leave each dated Dream entry and each archive copy unchanged.
- **STEWRD-CAP-200 — Code untouched:** WHILE the Story is built, the build session shall leave mason's product code, schemas, policies and exit codes unchanged.
- **STEWRD-CAP-200 — Chain current:** WHEN new memlog decisions date mason's Spec stage after its PRD, the build session shall reconcile the PRD and architecture by the chain-currency runbook.
- **STEWRD-CAP-200 — Suites pass:** WHEN the Story is done, each of `pyforge-mason-test` and `pyforge-mason-live-test` shall exit 0 in the `pyforge-mason` environment.
- **STEWRD-CAP-200 — Batches:** IF one build cannot hold every rewrite, THEN `bmad-agent-po` shall split the remaining lines into batches, each a ticket of Epic 52.
- **STEWRD-CAP-200 — Count at the end:** WHILE a batch of this Story is open, the plan shall report mason's count as not yet zero.

## Invariants & Boundaries

- Must not change: a requirement line's id, an archive copy, a dated Dream entry, mason's code, or the rules of the linter and the trace.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| Lint clean | the files doctor's `spec-lint` source reads for mason | no finding | `uv run _bmad/method/scripts/spec_lint.py --fail-on-findings <files>` exits 0; `pixi run -e pyforge-guild spec-lint-check` shows no `pyforge-mason` warn |
| Ids kept and traced | `tickets.py trace initiative-pyforge-mason` before and after | the same declared ids | diff of the two `trace` outputs' declared ids is empty |
| Decision first | each changed requirement line | one decision entry on mason's memlog, written before the line | `git log -p` on the ticket and the memlog |
| Detail kept | each capability line's former text | the same bytes under `## <id>` in the capabilities companion | compare the memlog-free `git show` text of the line with the companion paragraph |
| Checker untouched | `_bmad/method/scripts/spec_lint.py`, doctor's source | no diff | `git diff --stat` |
| Chain current | mason's spine after the decisions | current | `pixi run -e pyforge-guild chain-currency-sweep-check -- --project pyforge-mason` exits 0 |
| No silencing | the linter, doctor's `spec-lint` source, and any baseline or exemption list | no added entry | `git diff 9bab3a0565 -- _bmad/method/scripts/spec_lint.py src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/spec_lint.py` is empty |
| Count at the end | a batch of this Story still open | the plan names mason's count as not yet zero | read the plan |
| Evidence | the plan | starting count by rule and file; each changed id's text before and after; each wording reader | read the plan |
| Suites pass | mason's two suites | exit 0 | `pixi run -e pyforge-mason pyforge-mason-test` and `pixi run -e pyforge-mason pyforge-mason-live-test` |

Verify: `pixi run -e pyforge-guild spec-lint-check` reports no finding for `pyforge-mason`, and `pixi run -e pyforge-guild detectors-ci` exits 0.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/tickets/epic-mason-s-converted-history-passes-v7-s-rules/epic-mason-s-converted-history-passes-v7-s-rules.md, section Description (HARD boundaries)
- initiative — _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/initiative-pyforge-mason.md, section Requirements
- rulings — docs/dreams/pyforge-steward.md, entry "2026-12-18 — The operator rules that one pull request carries the 21 released Stories and the move's open deferrals"

## Notes

- needs: steward:165.9
- needs: doctor:83.11
- Decision: 2026-12-18 — operator rulings (dl), 'Yes, PRD keeps the detail (Recommended)', and (dm), 'Companion file (Recommended)', on `docs/dreams/pyforge-steward.md`. A line derived from the PRD becomes the one EARS clause that states its requirement, and the clauses it leaves out stay verbatim at the PRD's `FR-n`. A capability line becomes one intent clause and its former text moves verbatim into `capabilities-pyforge-mason/capabilities-pyforge-mason.md`.
- Counted 2026-12-18 at `9bab3a0565`: doctor's source reports 160 findings for mason in 4 files: 154 on the initiative ticket (64 `MASON-REQ` lines, 37 `MASON-CAP` lines and 7 `verified` sub-bullets under `MASON-CAP-1` to `MASON-CAP-7`), 4 on the cutover-seam Epic's ticket, 1 on the sentinel-key Epic's ticket and 1 on Epic 52's own ticket.
- Assumption: one decision entry per changed line, as the entry's verify says; the build may group lines that share one rewrite under one entry that names each id.
- Assumption: the seven `verified` sub-bullets are the capability's record of a 2026-09-11 re-verification, so they move with their capability's former text into the companion, into that capability's own `## MASON-CAP-n` section after its former-text paragraph (where doctor's `capability_effect` reads a `verified:` line).

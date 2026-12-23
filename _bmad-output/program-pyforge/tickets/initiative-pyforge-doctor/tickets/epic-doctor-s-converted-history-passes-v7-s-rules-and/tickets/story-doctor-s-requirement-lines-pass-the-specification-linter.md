---
id: 1
type: story
title: "Doctor's requirement lines pass the specification linter"
parent: epic-doctor-s-converted-history-passes-v7-s-rules-and
covers: [DOCTOR-CAP-106, STEWRD-CAP-200]
okrs: []
invariants: []
created: '2026-12-18'
story: 84-1-doctor-s-requirement-lines-pass-the-specification-linter
spec: spec-pyforge-doctor
difficulty: 'medium'
surface: ["_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/capabilities-pyforge-doctor/capabilities-pyforge-doctor.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-converted-history-passes-v7-s-rules-and/epic-doctor-s-converted-history-passes-v7-s-rules-and.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-converted-history-passes-v7-s-rules-and/tickets/tickets.toml", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/epic-doctor-s-detectors-read-the-v7-ticket-tree.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/prd-pyforge-doctor-2026-07-25/prd-pyforge-doctor-2026-07-25.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/architecture-pyforge-doctor-2026-07-25/architecture-pyforge-doctor-2026-07-25.md"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-converted-history-passes-v7-s-rules-and/epic-doctor-s-converted-history-passes-v7-s-rules-and.md
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/bmad_spec_lint/spec_lint.py
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/spec_lint.py
  - _bmad-output/projects/pyforge-doctor/CHAIN-CURRENCY-RUNBOOK.md
  - docs/dreams/pyforge-steward.md
after: ['83.11', '83.12']
refined: true
hitl: false
risk: low
---

# Doctor's requirement lines pass the specification linter

## Description

Every requirement line of doctor's initiative, and each line of another ticket that doctor's `spec-lint` source reads for doctor, is rewritten until v7's specification linter reports nothing on the files that source reads. A capability line becomes one intent clause and its former text moves verbatim into the initiative's capabilities companion (operator ruling 2026-12-18 (dm)); a line derived from the PRD becomes one EARS clause and the PRD keeps its detail (ruling (dl)).

## Requirements

- **STEWRD-CAP-200 — Lint clean:** WHEN the Story is done, the specification linter shall report zero findings on each file doctor's `spec-lint` source reads for the doctor station.
- **STEWRD-CAP-200 — Ids kept:** WHEN the build session rewrites a requirement line, the build session shall keep that line's id unchanged.
- **STEWRD-CAP-200 — Ids traced:** WHEN the Story is done, `tickets.py trace` shall declare the same set of ids for doctor's initiative as before the Story.
- **STEWRD-CAP-200 — Decision first:** WHEN the build session changes a requirement line, `bmad-agent-po` shall record that line's decision in doctor's `.memlog.md` before the change.
- **STEWRD-CAP-200 — Meaning kept:** WHEN the build session rewrites a requirement line, the new line shall state the capability or requirement that the old line stated.
- **STEWRD-CAP-200 — Own file:** WHEN a finding sits in another file doctor's source reads, the build session shall rewrite that line in its own file.
- **STEWRD-CAP-200 — No silencing:** WHILE the Story is built, the build session shall not baseline, exempt or silence any finding.
- **STEWRD-CAP-200 — Detail kept:** WHEN a capability line becomes one clause, the build session shall move its former text unchanged into doctor's capabilities companion, under that id's heading.
- **STEWRD-CAP-200 — Companion named:** WHEN the build session moves a capability's former text, that line's decision entry shall name the companion section that holds it.
- **STEWRD-CAP-200 — Rewrite fails:** IF a rewrite cannot clear a finding without a change of meaning, THEN the build session shall stop, naming its file and line.
- **STEWRD-CAP-200 — One becomes several:** IF a line cannot pass without becoming several lines, THEN the build session shall stop with a question for the operator.
- **STEWRD-CAP-200 — No agent:** IF the dispatched session cannot drive `bmad-agent-po`, THEN the build session shall stop with a report of that failure.
- **STEWRD-CAP-200 — Start count:** WHEN the build starts, the build session shall record the starting findings by rule and by file in the plan.
- **STEWRD-CAP-200 — Before and after:** WHEN the build session changes a requirement line, the build session shall record that id's text before and after in the plan.
- **STEWRD-CAP-200 — Wording readers:** IF a test or reader depends on a line's former wording, THEN the build session shall name that test or reader in the plan.
- **STEWRD-CAP-200 — Checker untouched:** WHILE the Story is built, the build session shall leave the linter's rules, its word limit and its file list unchanged.
- **STEWRD-CAP-200 — History untouched:** WHILE the Story is built, the build session shall leave each dated Dream entry and each archive copy unchanged.
- **STEWRD-CAP-200 — Code untouched:** WHILE the Story is built, the build session shall leave doctor's product code, schemas, policies and exit codes unchanged.
- **STEWRD-CAP-200 — Records kept:** WHEN a capability line's text holds a `verified:` mark, the build session shall move that text unchanged into the companion.
- **STEWRD-CAP-200 — Readers hold:** WHEN the Story is done, each of `capability-ledger-check`, `capability-effect-check` and `fr-without-cap-check` shall report what it reported before the Story.
- **STEWRD-CAP-200 — Chain current:** WHEN new memlog decisions date doctor's Spec stage after its PRD, the build session shall reconcile the PRD and architecture by the chain-currency runbook.
- **STEWRD-CAP-200 — Suites pass:** WHEN the Story is done, each of `pyforge-doctor-test` and `pyforge-doctor-live-test` shall exit 0 in the `pyforge-doctor` environment.
- **STEWRD-CAP-200 — Batches:** IF one build cannot hold every rewrite, THEN `bmad-agent-po` shall split the remaining lines into batches, each a ticket of Epic 84.
- **STEWRD-CAP-200 — Count at the end:** WHILE a batch of this Story is open, the plan shall report doctor's count as not yet zero.

## Invariants & Boundaries

- Must not change: a requirement line's id, an archive copy, a dated Dream entry, doctor's code, or the rules of the linter and the trace.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| Lint clean | the files doctor's `spec-lint` source reads for doctor | no finding | `uv run _bmad/method/scripts/spec_lint.py --fail-on-findings <files>` exits 0; `pixi run -e pyforge-guild spec-lint-check` shows no `pyforge-doctor` warn |
| Ids kept and traced | `tickets.py trace initiative-pyforge-doctor` before and after | the same declared ids | diff of the two `trace` outputs' declared ids is empty |
| Decision first | each changed requirement line | one decision entry on doctor's memlog, written before the line | `git log -p` on the ticket and the memlog |
| Detail kept | each capability line's former text | the same bytes under `## <id>` in the capabilities companion | compare the memlog-free `git show` text of the line with the companion paragraph |
| Checker untouched | `_bmad/method/scripts/spec_lint.py`, doctor's source | no diff | `git diff --stat` |
| Chain current | doctor's spine after the decisions | current | `pixi run -e pyforge-guild chain-currency-sweep-check -- --project pyforge-doctor` exits 0 |
| No silencing | the linter, doctor's `spec-lint` source, and any baseline or exemption list | no added entry | `git diff 9bab3a0565 -- _bmad/method/scripts/spec_lint.py src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/spec_lint.py` is empty |
| Count at the end | a batch of this Story still open | the plan names doctor's count as not yet zero | read the plan |
| Evidence | the plan | starting count by rule and file; each changed id's text before and after; each wording reader | read the plan |
| Readers hold | `capability-ledger-check`, `capability-effect-check`, `fr-without-cap-check` | the lines each printed at the Story's start | compare the two outputs |
| Suites pass | doctor's two suites | exit 0 | `pixi run -e pyforge-doctor pyforge-doctor-test` and `pixi run -e pyforge-doctor pyforge-doctor-live-test` |

Verify: `pixi run -e pyforge-guild spec-lint-check` reports no finding for `pyforge-doctor`, and `pixi run -e pyforge-guild detectors-ci` exits 0.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-converted-history-passes-v7-s-rules-and/epic-doctor-s-converted-history-passes-v7-s-rules-and.md, section Description (HARD boundaries)
- initiative — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md, section Requirements
- rulings — docs/dreams/pyforge-steward.md, entry "2026-12-18 — The operator rules that one pull request carries the 21 released Stories and the move's open deferrals"

## Notes

- needs: steward:165.9
- Decision: 2026-12-18 — operator rulings (dl), 'Yes, PRD keeps the detail (Recommended)', and (dm), 'Companion file (Recommended)', on `docs/dreams/pyforge-steward.md`. A line derived from the PRD becomes the one EARS clause that states its requirement, and the clauses it leaves out stay verbatim at the PRD's `FR-n`. A capability line becomes one intent clause and its former text moves verbatim into `capabilities-pyforge-doctor/capabilities-pyforge-doctor.md`.
- Counted 2026-12-19 at `ff891140a7`: doctor's source reports 285 findings for doctor in 3 files: 255 on the initiative ticket (40 `DOCTOR-REQ` lines, 107 `DOCTOR-CAP` lines, and one vague qualifier on line 72), 26 on Epic 83's ticket and 4 on Epic 84's own ticket.
- Assumption: one decision entry per changed line, as the entry's verify says; the build may group lines that share one rewrite under one entry that names each id.
- Assumption: the story brief of this lane said doctor's initiative holds 5 `verified:` sub-bullets; it holds none. The five lines with `verified:` text (`DOCTOR-CAP-18`, `26`, `29`, `32`, `84`) are capability lines whose own text names a `verified:` mark; they move whole into the companion like every capability line.

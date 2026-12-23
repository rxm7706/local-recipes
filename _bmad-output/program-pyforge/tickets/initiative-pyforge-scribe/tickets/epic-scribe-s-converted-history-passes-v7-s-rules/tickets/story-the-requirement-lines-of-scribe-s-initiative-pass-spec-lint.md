---
id: 1
type: story
title: "the requirement lines of scribe's initiative pass spec lint"
parent: epic-scribe-s-converted-history-passes-v7-s-rules
covers: [STEWRD-CAP-200]
okrs: []
invariants: []
created: '2026-12-18'
story: 45-1-the-requirement-lines-of-scribe-s-initiative-pass-spec-lint
spec: spec-pyforge-scribe
difficulty: 'medium'
surface: ["_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/capabilities-pyforge-scribe/capabilities-pyforge-scribe.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-scribe-s-converted-history-passes-v7-s-rules/epic-scribe-s-converted-history-passes-v7-s-rules.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-every-pre-rule-scribe-runtime-capability-sits-be/epic-every-pre-rule-scribe-runtime-capability-sits-be.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/prd-pyforge-scribe-2026-07-25/prd-pyforge-scribe-2026-07-25.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/architecture-pyforge-scribe-2026-07-25/architecture-pyforge-scribe-2026-07-25.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-scribe-s-converted-history-passes-v7-s-rules/tickets/tickets.toml"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-scribe-s-converted-history-passes-v7-s-rules/epic-scribe-s-converted-history-passes-v7-s-rules.md
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/bmad_spec_lint/spec_lint.py
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/spec_lint.py
  - _bmad-output/projects/pyforge-doctor/CHAIN-CURRENCY-RUNBOOK.md
  - docs/dreams/pyforge-steward.md
after: []
refined: true
hitl: false
risk: low
---

# the requirement lines of scribe's initiative pass spec lint

## Description

Every requirement line of scribe's initiative, and the two requirement lines of other tickets that doctor's `spec-lint` source reads for scribe, is rewritten until v7's specification linter reports nothing. A heading line gains its verb. A capability line becomes one intent clause, and its former text moves, byte for byte, into scribe's capabilities companion (operator rulings (dl) and (dm) of 2026-12-18).

## Requirements

- **STEWRD-CAP-200 — Lint clean:** WHEN the Story is done, the specification linter shall report zero findings on each file doctor's `spec-lint` source reads for scribe.
- **STEWRD-CAP-200 — Ids kept:** WHEN the build session rewrites a requirement line, the build session shall keep that line's id unchanged.
- **STEWRD-CAP-200 — Ids traced:** WHEN the Story is done, `tickets.py trace` shall declare the same set of ids for scribe's initiative as before the Story.
- **STEWRD-CAP-200 — Decision first:** WHEN the build session changes a requirement line, `bmad-agent-po` shall record that line's decision in scribe's `.memlog.md` before the change.
- **STEWRD-CAP-200 — Meaning kept:** WHEN the build session rewrites a requirement line, the new line shall state the requirement that the old line stated.
- **STEWRD-CAP-200 — Heading verb:** WHEN a requirement line is only its PRD heading, the build session shall add a verb from that `FR-n`'s body.
- **STEWRD-CAP-200 — Companion text:** WHEN the build session rewrites a capability line, the build session shall move the line's former text, byte for byte, into the companion under `## <id>`.
- **STEWRD-CAP-200 — Companion listed:** WHEN the companion exists, the build session shall list it in the initiative's `companions:`, in its References and in this Story's `surface`.
- **STEWRD-CAP-200 — Companion named:** WHEN the build session records a capability line's decision, the decision shall name `capabilities-pyforge-scribe.md` and that line's section.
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
- **STEWRD-CAP-200 — Code untouched:** WHILE the Story is built, the build session shall leave scribe's product code, schemas, policies and exit codes unchanged.
- **STEWRD-CAP-200 — Chain current:** WHEN new memlog decisions date scribe's Spec stage after its PRD, the build session shall reconcile the PRD and architecture by the chain-currency runbook.
- **STEWRD-CAP-200 — Suites pass:** WHEN the Story is done, each of `pyforge-scribe-test` and `pyforge-scribe-live-test` shall exit 0 in the `pyforge-scribe` environment.
- **STEWRD-CAP-200 — Batches:** IF one build cannot hold every rewrite, THEN `bmad-agent-po` shall split the remaining lines into batches, each a ticket of Epic 45.
- **STEWRD-CAP-200 — Count at the end:** WHILE a batch of this Story is open, the plan shall report scribe's count as not yet zero.

## Invariants & Boundaries

- Must not change: a requirement line's id, an archive copy, a dated Dream entry, scribe's code, or the rules of the linter and the trace.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| Lint clean | the files doctor's `spec-lint` source reads for scribe | no finding | `uv run _bmad/method/scripts/spec_lint.py --fail-on-findings <files>` exits 0; `pixi run -e pyforge-guild spec-lint-check` shows no `pyforge-scribe` warn |
| Ids kept and traced | `tickets.py trace initiative-pyforge-scribe` before and after | the same declared ids | diff of the two `trace` outputs' declared ids is empty |
| Decision first | each changed requirement line | one decision entry on scribe's memlog, written before the line | `git log -p` on the ticket and the memlog |
| Companion text | each capability line's former text | the same bytes under `## <id>` in the companion | the plan's check of every section against the line at the Story's start |
| Checker untouched | `_bmad/method/scripts/spec_lint.py`, doctor's source | no diff | `git diff --stat` |
| Chain current | scribe's spine after the decisions | current | `pixi run -e pyforge-guild chain-currency-sweep-check` exits 0 |
| Count at the end | a batch of this Story still open | the plan names scribe's count as not yet zero | read the plan |
| Evidence | the plan | starting count by rule and file; each changed id's text before and after; each wording reader | read the plan |
| Suites pass | scribe's two suites | exit 0 | `pixi run -e pyforge-scribe pyforge-scribe-test` and `pixi run -e pyforge-scribe pyforge-scribe-live-test` |

Verify: `pixi run -e pyforge-guild spec-lint-check` reports no finding for `pyforge-scribe`, and `pixi run -e pyforge-guild detectors-ci` exits 0.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-scribe-s-converted-history-passes-v7-s-rules/epic-scribe-s-converted-history-passes-v7-s-rules.md, section Description (HARD boundaries)
- initiative — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md, section Requirements
- rulings — docs/dreams/pyforge-steward.md, entry "2026-12-18 — The operator rules that one pull request carries the released Stories and the move's open deferrals", rulings (dl) and (dm)

## Notes

- needs: steward:165.9
- needs: steward:164.4
- needs: doctor:83.11
- Decision: 2026-12-18 — operator rulings (dg), 'One PR, subagent lanes (Recommended)', (dl), 'Yes, PRD keeps the detail (Recommended)', and (dm), 'Companion file (Recommended)'. The lane builds this Story on branch `v7c-scribe`; each capability line's former text lives in `capabilities-pyforge-scribe/capabilities-pyforge-scribe.md`.
- Counted 2026-12-18 at `7978755c61`: doctor's source reports 104 findings for scribe in 3 files: 102 on the initiative ticket (64 requirement lines: 26 `SCRIBE-REQ-n`, each a PRD heading, and 38 `SCRIBE-CAP-n`), 1 on the Requirements line of Epic 29's ticket and 1 on Epic 45's own ticket.
- Assumption: one decision entry per changed line, as the entry's verify says; the build may group lines that share one rewrite under one entry that names each id.

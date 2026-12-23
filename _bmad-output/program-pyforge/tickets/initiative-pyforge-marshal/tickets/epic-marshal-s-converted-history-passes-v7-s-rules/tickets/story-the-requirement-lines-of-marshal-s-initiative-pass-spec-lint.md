---
id: 1
type: story
title: "the requirement lines of marshal's initiative pass spec_lint"
parent: epic-marshal-s-converted-history-passes-v7-s-rules
covers: [STEWRD-CAP-200]
okrs: []
invariants: []
created: '2026-12-18'
story: 140-1-the-requirement-lines-of-marshal-s-initiative-pass-spec-lint
spec: spec-pyforge-marshal
difficulty: 'medium'
surface: ["_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/capabilities-pyforge-marshal/capabilities-pyforge-marshal.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-marshal-s-converted-history-passes-v7-s-rules/epic-marshal-s-converted-history-passes-v7-s-rules.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-token-economy-in-effect/epic-token-economy-in-effect.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-every-marshal-requirement-derives-from-a-capabil/epic-every-marshal-requirement-derives-from-a-capabil.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-every-pre-rule-marshal-runtime-capability-sits-b/epic-every-pre-rule-marshal-runtime-capability-sits-b.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-loop-homes-resolve-in-one-place-antigravity-and/epic-loop-homes-resolve-in-one-place-antigravity-and.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-marshal-runs-on-the-ticket-tree/epic-marshal-runs-on-the-ticket-tree.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/prd-pyforge-marshal-2026-07-25/prd-pyforge-marshal-2026-07-25.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/architecture-pyforge-marshal-2026-07-25/architecture-pyforge-marshal-2026-07-25.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-marshal-s-converted-history-passes-v7-s-rules/tickets/tickets.toml", "src/shared/packages/pyforge-marshal/tests/meta/test_spec_names_live_paths.py"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-marshal-s-converted-history-passes-v7-s-rules/epic-marshal-s-converted-history-passes-v7-s-rules.md
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/bmad_spec_lint/spec_lint.py
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/spec_lint.py
  - _bmad-output/projects/pyforge-doctor/CHAIN-CURRENCY-RUNBOOK.md
  - docs/dreams/pyforge-steward.md
after: ['139.2', '139.6', '139.19']
refined: true
hitl: false
risk: low
---

# the requirement lines of marshal's initiative pass spec_lint

## Description

Every requirement line of marshal's initiative, and each line of another ticket that doctor's `spec-lint` source reads for marshal, is rewritten until v7's specification linter reports nothing on the files that source reads. A capability line becomes one intent clause and its former text moves verbatim into the initiative's capabilities companion (operator ruling 2026-12-18 (dm)); a line derived from the PRD becomes one EARS clause and the PRD keeps its detail (ruling (dl)).

## Requirements

- **STEWRD-CAP-200 — Lint clean:** WHEN the Story is done, the specification linter shall report zero findings on each file doctor's `spec-lint` source reads for marshal.
- **STEWRD-CAP-200 — Ids kept:** WHEN the build session rewrites a requirement line, the build session shall keep that line's id unchanged.
- **STEWRD-CAP-200 — Ids traced:** WHEN the Story is done, `tickets.py trace` shall declare the same set of ids for marshal's initiative as before the Story.
- **STEWRD-CAP-200 — Decision first:** WHEN the build session changes a requirement line, `bmad-agent-po` shall record that line's decision in marshal's `.memlog.md` before the change.
- **STEWRD-CAP-200 — Meaning kept:** WHEN the build session rewrites a requirement line, the new line shall state the capability or requirement that the old line stated.
- **STEWRD-CAP-200 — Own file:** WHEN a finding sits in another file doctor's source reads, the build session shall rewrite that line in its own file.
- **STEWRD-CAP-200 — No silencing:** WHILE the Story is built, the build session shall not baseline, exempt or silence any finding.
- **STEWRD-CAP-200 — Detail kept:** WHEN a capability line becomes one clause, the build session shall move its former text unchanged into marshal's capabilities companion, under that id's heading.
- **STEWRD-CAP-200 — Companion named:** WHEN the build session moves a capability's former text, that line's decision entry shall name the companion section that holds it.
- **STEWRD-CAP-200 — Rewrite fails:** IF a rewrite cannot clear a finding without a change of meaning, THEN the build session shall stop, naming its file and line.
- **STEWRD-CAP-200 — One becomes several:** IF a line cannot pass without becoming several lines, THEN the build session shall stop with a question for the operator.
- **STEWRD-CAP-200 — No agent:** IF the dispatched session cannot drive `bmad-agent-po`, THEN the build session shall stop with a report of that failure.
- **STEWRD-CAP-200 — Start count:** WHEN the build starts, the build session shall record the starting findings by rule and by file in the plan.
- **STEWRD-CAP-200 — Before and after:** WHEN the build session changes a requirement line, the build session shall record that id's text before and after in the plan.
- **STEWRD-CAP-200 — Wording readers:** IF a test or reader depends on a line's former wording, THEN the build session shall name that test or reader in the plan.
- **STEWRD-CAP-200 — Checker untouched:** WHILE the Story is built, the build session shall leave the linter's rules, its word limit and its file list unchanged.
- **STEWRD-CAP-200 — History untouched:** WHILE the Story is built, the build session shall leave each dated Dream entry and each archive copy unchanged.
- **STEWRD-CAP-200 — Code untouched:** WHILE the Story is built, the build session shall leave marshal's product code, schemas, policies and exit codes unchanged.
- **STEWRD-CAP-200 — Chain current:** WHEN new memlog decisions date marshal's Spec stage after its PRD, the build session shall reconcile the PRD and architecture by the chain-currency runbook.
- **STEWRD-CAP-200 — Fold damage:** WHEN the fold damaged a requirement line, the build session shall restore it from its PRD `FR-n` definition, with its own decision entry.
- **STEWRD-CAP-200 — Surface globs:** WHEN a surface glob on the initiative ticket names a v6 path, the build session shall re-point it to the path's v7 home.
- **STEWRD-CAP-200 — Readers follow:** WHEN a capability's former text moves to the companion, the build session shall update each station test that reads it from the line.
- **STEWRD-CAP-200 — Suites pass:** WHEN the Story is done, each of `pyforge-marshal-test` and `pyforge-marshal-live-test` shall exit 0 in the `pyforge-marshal` environment.
- **STEWRD-CAP-200 — Batches:** IF one build cannot hold every rewrite, THEN `bmad-agent-po` shall split the remaining lines into batches, each a ticket of Epic 140.
- **STEWRD-CAP-200 — Count at the end:** WHILE a batch of this Story is open, the plan shall report marshal's count as not yet zero.

## Invariants & Boundaries

- Must not change: a requirement line's id, an archive copy, a dated Dream entry, marshal's code, or the rules of the linter and the trace.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| Lint clean | the files doctor's `spec-lint` source reads for marshal | no finding | `uv run _bmad/method/scripts/spec_lint.py --fail-on-findings <files>` exits 0; `pixi run -e pyforge-guild spec-lint-check` shows no `pyforge-marshal` warn |
| Ids kept and traced | `tickets.py trace initiative-pyforge-marshal` before and after | the same declared ids | diff of the two `trace` outputs' declared ids is empty |
| Decision first | each changed requirement line | one decision entry on marshal's memlog, written before the line | `git log -p` on the ticket and the memlog |
| Detail kept | each capability line's former text | the same bytes under `## <id>` in the capabilities companion | compare the memlog-free `git show` text of the line with the companion paragraph |
| Checker untouched | `_bmad/method/scripts/spec_lint.py`, doctor's source | no diff | `git diff --stat` |
| Chain current | marshal's spine after the decisions | current | `pixi run -e pyforge-guild chain-currency-sweep-check -- --project pyforge-marshal` exits 0 |
| No silencing | the linter, doctor's `spec-lint` source, and any baseline or exemption list | no added entry | `git diff e05a1a8692 -- _bmad/method/scripts/spec_lint.py src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/spec_lint.py` is empty |
| Count at the end | a batch of this Story still open | the plan names marshal's count as not yet zero | read the plan |
| Evidence | the plan | starting count by rule and file; each changed id's text before and after; each wording reader | read the plan |
| Suites pass | marshal's two suites | exit 0 | `pixi run -e pyforge-marshal pyforge-marshal-test` and `pixi run -e pyforge-marshal pyforge-marshal-live-test` |

Verify: `pixi run -e pyforge-guild spec-lint-check` reports no finding for `pyforge-marshal`, and `pixi run -e pyforge-guild detectors-ci` exits 0.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-marshal-s-converted-history-passes-v7-s-rules/epic-marshal-s-converted-history-passes-v7-s-rules.md, section Description (HARD boundaries)
- initiative — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements
- rulings — docs/dreams/pyforge-steward.md, entry "2026-12-18 — The operator rules that one pull request carries the 21 released Stories and the move's open deferrals"

## Notes

- needs: steward:165.9
- needs: doctor:83.11
- Decision: 2026-12-18 — operator rulings (dl), 'Yes, PRD keeps the detail (Recommended)', and (dm), 'Companion file (Recommended)', on `docs/dreams/pyforge-steward.md`. A line derived from the PRD becomes the one EARS clause that states its requirement, and the clauses it leaves out stay verbatim at the PRD's `FR-n`. A capability line becomes one intent clause and its former text moves verbatim into `capabilities-pyforge-marshal/capabilities-pyforge-marshal.md`.
- Counted 2026-12-19 at `e05a1a8692`: doctor's source reads 142 files for marshal and reports 1,069 findings in 7 of them (`ears-missing-pattern` 730, `ste-sentence-length` 336, `ste-vague-qualifier` 3): 941 on the initiative ticket (265 `MARSHL-REQ` lines, 312 `MARSHL-CAP` lines, 17 `CORE-CAP` lines, 8 `TEST-CAP` lines, and the findings those 602 lines carry twice or three times), 127 on five open Epics' Requirements and 1 on Epic 140's own line.
- Wording reader: `src/shared/packages/pyforge-marshal/tests/meta/test_spec_names_live_paths.py` (`pyforge-marshal-live-test`) reads each `- MARSHL-CAP-n:` line of the initiative ticket for the paths and checks it names; it reads the capabilities companion after the rewrite.
- Assumption: one decision entry per changed line, as the entry's verify says; the build may group lines that share one rewrite under one entry that names each id.

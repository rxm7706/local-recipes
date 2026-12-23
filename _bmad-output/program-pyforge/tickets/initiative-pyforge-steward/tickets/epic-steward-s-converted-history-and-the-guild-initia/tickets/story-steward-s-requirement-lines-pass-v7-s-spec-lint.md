---
id: 1
type: story
title: "steward's requirement lines pass v7's spec lint"
parent: epic-steward-s-converted-history-and-the-guild-initia
covers: [STEWRD-CAP-195, STEWRD-CAP-200, STEWRD-REQ-73]
okrs: []
invariants: []
created: '2026-12-18'
story: 166-1-steward-s-requirement-lines-pass-v7-s-spec-lint
spec: spec-pyforge-steward
difficulty: 'medium'
surface: ["_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/capabilities-pyforge-steward/capabilities-pyforge-steward.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-steward-s-converted-history-and-the-guild-initia/epic-steward-s-converted-history-and-the-guild-initia.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-an-nkp-cluster-with-the-data-science-pack-runs-f/epic-an-nkp-cluster-with-the-data-science-pack-runs-f.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-every-pre-rule-steward-runtime-capability-sits-b/epic-every-pre-rule-steward-runtime-capability-sits-b.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-the-estate-installs-bmad-v7-from-a-lock-and-its/epic-the-estate-installs-bmad-v7-from-a-lock-and-its.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-the-preflight-and-a-pr-s-ci-answer-within-a-meas/epic-the-preflight-and-a-pr-s-ci-answer-within-a-meas.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-the-reset-bmad-marketplace-is-a-skill-store-on-t/epic-the-reset-bmad-marketplace-is-a-skill-store-on-t.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-the-session-hook-reaches-every-first-class-harne/epic-the-session-hook-reaches-every-first-class-harne.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/prd-pyforge-steward-2026-07-25/prd-pyforge-steward-2026-07-25.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/architecture-pyforge-steward-2026-07-25/architecture-pyforge-steward-2026-07-25.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-steward-s-converted-history-and-the-guild-initia/tickets/tickets.toml", "src/shared/packages/pyforge-steward/tests/meta/test_public_contract.py"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-steward-s-converted-history-and-the-guild-initia/epic-steward-s-converted-history-and-the-guild-initia.md
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/bmad_spec_lint/spec_lint.py
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/spec_lint.py
  - _bmad-output/projects/pyforge-doctor/CHAIN-CURRENCY-RUNBOOK.md
  - docs/dreams/pyforge-steward.md
after: ['165.9']
refined: true
hitl: false
risk: low
---

# steward's requirement lines pass v7's spec lint

## Description

Every requirement line of steward's initiative, and each line of another ticket that doctor's `spec-lint` source reads for steward, is rewritten until v7's specification linter reports nothing on the files that source reads. A capability line becomes one intent clause and its former text moves verbatim into the initiative's capabilities companion (operator ruling 2026-12-18 (dm)); a line derived from the PRD becomes one EARS clause and the PRD keeps its detail (ruling (dl)).

## Requirements

- **STEWRD-CAP-200 — Lint clean:** WHEN the Story is done, the specification linter shall report zero findings on each file doctor's `spec-lint` source reads for steward.
- **STEWRD-CAP-195 — Ids kept:** WHEN the build session rewrites a requirement line, the build session shall keep that line's id unchanged.
- **STEWRD-CAP-195 — Ids traced:** WHEN the Story is done, `tickets.py trace` shall declare the same set of ids for steward's initiative as before the Story.
- **STEWRD-CAP-200 — Decision first:** WHEN the build session changes a requirement line, `bmad-agent-po` shall record that line's decision in steward's `.memlog.md` before the change.
- **STEWRD-CAP-200 — Meaning kept:** WHEN the build session rewrites a requirement line, the new line shall state the capability or requirement that the old line stated.
- **STEWRD-CAP-200 — Own file:** WHEN a finding sits in another file doctor's source reads, the build session shall rewrite that line in its own file.
- **STEWRD-CAP-200 — No silencing:** WHILE the Story is built, the build session shall not baseline, exempt or silence any finding.
- **STEWRD-CAP-200 — Detail kept:** WHEN a capability line becomes one clause, the build session shall move its former text unchanged into steward's capabilities companion, under that id's heading.
- **STEWRD-CAP-200 — Companion named:** WHEN the build session moves a capability's former text, that line's decision entry shall name the companion section that holds it.
- **STEWRD-CAP-200 — Rewrite fails:** IF a rewrite cannot clear a finding without a change of meaning, THEN the build session shall stop, naming its file and line.
- **STEWRD-CAP-200 — One becomes several:** IF a line cannot pass without becoming several lines, THEN the build session shall stop with a question for the operator.
- **STEWRD-CAP-200 — No agent:** IF the dispatched session cannot drive `bmad-agent-po`, THEN the build session shall stop with a report of that failure.
- **STEWRD-CAP-200 — Start count:** WHEN the build starts, the build session shall record the starting findings by rule and by file in the plan.
- **STEWRD-CAP-200 — Before and after:** WHEN the build session changes a requirement line, the build session shall record that id's text before and after in the plan.
- **STEWRD-CAP-200 — Wording readers:** IF a test or reader depends on a line's former wording, THEN the build session shall name that test or reader in the plan.
- **STEWRD-CAP-200 — Checker untouched:** WHILE the Story is built, the build session shall leave the linter's rules, its word limit and its file list unchanged.
- **STEWRD-CAP-200 — History untouched:** WHILE the Story is built, the build session shall leave each dated Dream entry and each archive copy unchanged.
- **STEWRD-CAP-200 — Code untouched:** WHILE the Story is built, the build session shall leave steward's product code, schemas, policies and exit codes unchanged.
- **STEWRD-CAP-200 — Reader follows:** IF a steward test reads a capability's former wording from its line, THEN the build session shall change that test to read the capabilities companion.
- **STEWRD-CAP-200 — Chain current:** WHEN new memlog decisions date steward's Spec stage after its PRD, the build session shall reconcile the PRD and architecture by the chain-currency runbook.
- **STEWRD-CAP-200 — Suites pass:** WHEN the Story is done, each of `pyforge-steward-test` and `pyforge-steward-live-test` shall exit 0 in the `pyforge-steward` environment.
- **STEWRD-CAP-200 — Batches:** IF one build cannot hold every rewrite, THEN `bmad-agent-po` shall split the remaining lines into batches, each a ticket of Epic 166.
- **STEWRD-CAP-200 — Count at the end:** WHILE a batch of this Story is open, the plan shall report steward's count as not yet zero.

## Invariants & Boundaries

- Must not change: a requirement line's id, an archive copy, a dated Dream entry, steward's code, or the rules of the linter and the trace.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| Lint clean | the files doctor's `spec-lint` source reads for steward | no finding | `uv run _bmad/method/scripts/spec_lint.py --fail-on-findings <files>` exits 0; `pixi run -e pyforge-guild spec-lint-check` shows no `pyforge-steward` warn |
| Ids kept and traced | `tickets.py trace initiative-pyforge-steward` before and after | the same declared ids | diff of the two `trace` outputs' declared ids is empty |
| Decision first | each changed requirement line | one decision entry on steward's memlog, written before the line | `git log -p` on the ticket and the memlog |
| Detail kept | each capability line's former text | the same bytes under `## <id>` in the capabilities companion | compare the memlog-free `git show` text of the line with the companion paragraph |
| Checker untouched | `_bmad/method/scripts/spec_lint.py`, doctor's source | no diff | `git diff --stat` |
| Chain current | steward's spine after the decisions | current | `pixi run -e pyforge-guild chain-currency-sweep-check -- --project pyforge-steward` exits 0 |
| No silencing | the linter, doctor's `spec-lint` source, and any baseline or exemption list | no added entry | `git diff 9bab3a0565 -- _bmad/method/scripts/spec_lint.py src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/spec_lint.py` is empty |
| Count at the end | a batch of this Story still open | the plan names steward's count as not yet zero | read the plan |
| Evidence | the plan | starting count by rule and file; each changed id's text before and after; each wording reader | read the plan |
| Suites pass | steward's two suites | exit 0 | `pixi run -e pyforge-steward pyforge-steward-test` and `pixi run -e pyforge-steward pyforge-steward-live-test` |

Verify: `pixi run -e pyforge-guild spec-lint-check` reports no finding for `pyforge-steward`, and `pixi run -e pyforge-guild detectors-ci` exits 0.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-steward-s-converted-history-and-the-guild-initia/epic-steward-s-converted-history-and-the-guild-initia.md, section Description (HARD boundaries)
- initiative — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements
- rulings — docs/dreams/pyforge-steward.md, entry "2026-12-18 — The operator rules that one pull request carries the 21 released Stories and the move's open deferrals"

## Notes

- needs: doctor:83.11
- Decision: 2026-12-18 — operator rulings (dl), 'Yes, PRD keeps the detail (Recommended)', and (dm), 'Companion file (Recommended)', on `docs/dreams/pyforge-steward.md`. A line derived from the PRD becomes the one EARS clause that states its requirement, and the clauses it leaves out stay verbatim at the PRD's `FR-n`. A capability line becomes one intent clause and its former text moves verbatim into `capabilities-pyforge-steward/capabilities-pyforge-steward.md`.
- Counted 2026-12-19 at `1e16303b39` (the lane's base): doctor's source reads 173 files for steward and the linter checks 15. 685 findings: 623 on the initiative ticket (74 `STEWRD-REQ` lines, 251 capability lines under the prefixes `STEWRD`, `UNIFY`, `CUTOVR`, `PLTFRM`, `REGEN`, `CAPBLT` and `ACCEL`, and 36 `verified` sub-bullets) and 62 on seven Epic tickets (the Requirements lines of six open Epics and Epic 166's own three).
- Assumption: one decision entry per changed line, as the entry's verify says; the build may group lines that share one rewrite under one entry that names each id.
- Assumption: the 36 `verified` sub-bullets are each capability's record of a re-verification, so they move with their capability's former text into the companion, into that capability's own `## <PREFIX>-CAP-n` section after its former-text paragraph (where doctor's `capability_effect` reads a `verified:` line).

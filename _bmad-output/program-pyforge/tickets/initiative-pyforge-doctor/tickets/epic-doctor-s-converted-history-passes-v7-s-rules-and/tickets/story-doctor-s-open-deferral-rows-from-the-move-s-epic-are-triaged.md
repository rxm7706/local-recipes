---
id: 5
type: story
title: "doctor's open deferral rows from the move's Epic are triaged"
parent: epic-doctor-s-converted-history-passes-v7-s-rules-and
covers: [STEWRD-CAP-200]
okrs: []
invariants: []
created: '2026-12-18'
spec: spec-pyforge-doctor
difficulty: 'medium'
surface: ["_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/deferred-work-ledger.md", "scripts/detectors.py", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/board.py", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/capability_effect.py", "src/shared/packages/pyforge-doctor/tests/unit/test_sources_board_chain_completeness.py", "src/shared/packages/pyforge-doctor/tests/unit/test_sources_capability_effect_verified.py", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/store.py", "src/shared/packages/pyforge-doctor/tests/unit/test_sources_store.py", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py", "src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_deferred_work.py", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/__main__.py", "src/shared/packages/pyforge-doctor/tests/unit/test_cli_check.py", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/status_body_consistency.py", "src/shared/packages/pyforge-doctor/tests/unit/test_sources_status_body_open_questions.py", "scripts/deferred_work_promote.py", "tests/scripts/test_deferred_work_promote.py", "scripts/spec_surface_check.py", "scripts/spec_surface_allowlist.txt", "src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_chain_spec_surface.py", "src/shared/packages/pyforge-doctor/tests/unit/test_cutover_parity_spec_surface.py", "src/shared/packages/pyforge-doctor/tests/meta/test_source_independence.py", "src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_board.py", "src/shared/packages/pyforge-doctor/tests/unit/test_sources_hunk_survival_citations.py", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/capability_ledger.py", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/docs_currency.py", "src/shared/packages/pyforge-doctor/tests/unit/test_sources_docs_currency.py", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/bmad_method.py", "src/shared/packages/pyforge-doctor/tests/unit/test_sources_bmad_method.py", "src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_chain_source_spec_resolution.py", "docs/how-to/run-and-understand-detectors.md", "docs/how-to/diagnose-with-doctor.md"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/deferred-work-ledger.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-converted-history-passes-v7-s-rules-and/epic-doctor-s-converted-history-passes-v7-s-rules-and.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - docs/dreams/pyforge-steward.md
  - scripts/deferred_work_check.py
after: []
refined: true
hitl: false
risk: medium
---

# doctor's open deferral rows from the move's Epic are triaged

## Description

Each row of doctor's deferred-work ledger that the move's Epic 83 left open is fixed, closed as obsolete or retired on file:line evidence, or kept open with a written reason. Fix-now is the default, so a row is kept open only when its fix is not this Story's to make.

## Requirements

- **STEWRD-CAP-200 — Every row ends:** WHEN the Story is done, each Epic 83 row of doctor's ledger shall read `resolved` or carry a dated `verified:` reason.
- **STEWRD-CAP-200 — Fixed line:** WHEN the build session fixes a row, the fix commit shall carry that row's `resolved` status and its `fixed:` resolution line.
- **STEWRD-CAP-200 — Hunks pinned:** WHEN the build session commits a fix, `prove-rows --per-hunk` shall exit 0 on that commit or on the next.
- **STEWRD-CAP-200 — Red first:** WHEN the build session fixes code, the build session shall record in the plan a test run red without the fix.
- **STEWRD-CAP-200 — Closed on evidence:** WHEN the build session closes a row as obsolete or retired, the resolution line shall cite file:line evidence read in this Story.
- **STEWRD-CAP-200 — Kept with reason:** WHEN the build session keeps a row open, the `verified:` line shall cite a path and line or a command with its exit code.
- **STEWRD-CAP-200 — Shared file:** IF a row's fix needs a shared file, THEN the build session shall keep the row open and propose the change to the lead.
- **STEWRD-CAP-200 — Planning rows wait:** IF a row's location sits under the program's planning store, THEN the build session shall leave that row unchanged for after the rewrite.
- **STEWRD-CAP-200 — Gate sources untouched:** WHILE the Story is built, the build session shall leave doctor's `spec_lint` and `ticket_trace` sources and their baseline unchanged.
- **STEWRD-CAP-200 — Start count:** WHEN the build starts, the build session shall record in the plan the open rows counted by severity.
- **STEWRD-CAP-200 — Suites pass:** WHEN the Story is done, each of `pyforge-doctor-test` and `pyforge-doctor-live-test` shall exit 0 in the `pyforge-doctor` environment.

## Invariants & Boundaries

- Must not change: a row's id, its other fields, another station's ledger, a dated Dream entry, an archive copy, or doctor's exit codes.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| Every row ends | doctor's ledger after the Story | no Epic 83 row `open` without a `verified:` reason | `pixi run -e pyforge-guild deferred-work-check` and a read of the ledger |
| Fixed line | each fix commit | the row's status and `fixed:` line in the same commit | `git show --stat <commit>` |
| Hunks pinned | each fix commit | no unpinned hunk | `pyforge steward preflight prove-rows --per-hunk` exits 0 |
| Red first | each code fix | a red run recorded in the plan | read the plan |
| Gate sources untouched | doctor's `spec_lint` and `ticket_trace` sources and `ticket-trace-baseline.json` | no diff | `git diff f8cc31fc9f --stat` |
| Suites pass | doctor's two suites | exit 0 | `pixi run -e pyforge-doctor pyforge-doctor-test` and `pixi run -e pyforge-doctor pyforge-doctor-live-test` |

Verify: `pixi run -e pyforge-guild deferred-work-check` reports no Epic 83 row of doctor's open without a reason, and both doctor suites exit 0.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-converted-history-passes-v7-s-rules-and/epic-doctor-s-converted-history-passes-v7-s-rules-and.md, section Description
- initiative — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Capabilities (STEWRD-CAP-200)
- rulings — docs/dreams/pyforge-steward.md, entry of 2026-12-18, rulings (dh) and (di)

## Notes

- ruling (dh): one triage Story per station, under its rewrite Epic
- ruling (di): every row, low ones included
- Decision: 2026-12-18 — doctor Stories 84.3 and 84.4 change doctor's `spec_lint` and `ticket_trace` sources and `ticket-trace-baseline.json` later in this effort, so a row on them stays open with that reason (the lead's lane message).
- Counted 2026-12-18 on main `7978755c61`: 100 open rows (1 high, 17 medium, 82 low).

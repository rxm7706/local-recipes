---
id: 3
type: story
title: "marshal's open deferral rows from the move's Epic are triaged"
parent: epic-marshal-s-converted-history-passes-v7-s-rules
covers: [STEWRD-CAP-200]
okrs: []
invariants: []
created: '2026-12-18'
story: 140-3-marshal-s-open-deferral-rows-from-the-move-s-epic-are-triaged
spec: spec-pyforge-marshal
difficulty: 'medium'
surface: ["_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/deferred-work-ledger.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-marshal-s-converted-history-passes-v7-s-rules/tickets/tickets.toml", "src/shared/packages/pyforge-testing-kit/tests/meta/test_ticket_store_imports.py", "src/shared/packages/pyforge-marshal/tests/unit/test_ticket_dispatch_readers.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/seed/detect/referenced_deps.py", "src/shared/packages/pyforge-marshal/tests/unit/test_seed_detect_referenced_deps.py", "src/shared/packages/pyforge-marshal/tests/unit/test_seed_verbs_update.py", "src/shared/packages/pyforge-marshal/tests/unit/test_spec_deps.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch.py", "src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_project_root.py", "src/shared/packages/pyforge-marshal/tests/unit/test_status.py", "src/shared/packages/pyforge-marshal/tests/meta/test_fleet_picture_attention_dispatch_refused.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/status.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/spec_low_risk.py", "src/shared/packages/pyforge-marshal/tests/integration/test_init_worktree.py", "src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_harness_done.py", "src/shared/packages/pyforge-marshal/tests/unit/test_dispatch.py", "scripts/fleet_scan.py", "tests/scripts/test_fleet_scan_archive.py", "tests/scripts/test_bmad_drift_check_specs_retired.py", "src/shared/packages/pyforge-marshal/tests/unit/test_ticket_feed.py", "src/shared/packages/pyforge-marshal/tests/unit/test_model_list_refresh.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/adapters/harness_bmadloop.py", "src/shared/packages/pyforge-marshal/tests/unit/test_harness_bmadloop_preflight.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/retire.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/deploy.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/promotion.py"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/deferred-work-ledger.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-marshal-s-converted-history-passes-v7-s-rules/epic-marshal-s-converted-history-passes-v7-s-rules.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/marshal-policy.toml
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - scripts/deferred_work_check.py
  - docs/dreams/pyforge-steward.md
after: []
refined: true
hitl: false
risk: medium
---

# marshal's open deferral rows from the move's Epic are triaged

## Description

Each row of marshal's deferred-work ledger that the move's Epic 139 left open is fixed, closed as obsolete or retired on file:line evidence, or kept open with a written reason. This is marshal's triage Story of the move's follow-ups (operator rulings 2026-12-18 (dh) and (di)).

## Requirements

- **STEWRD-CAP-200 — No silent row:** WHEN the Story is done, marshal's ledger shall hold no Epic 139 row that reads `status: open` without a dated reason line.
- **STEWRD-CAP-200 — Fixed in one commit:** WHEN the build session fixes a row, the fix commit shall carry that row's `status: resolved` and its `fixed:` resolution line.
- **STEWRD-CAP-200 — Hunks pinned:** WHEN a fix commit is made, `prove-rows --per-hunk` shall exit 0 on the branch after it.
- **STEWRD-CAP-200 — Red first:** WHEN the build session fixes a row in code, the plan shall record the new test's red run without the fix.
- **STEWRD-CAP-200 — Closed on evidence:** WHEN the build session closes a row as obsolete or retired, its resolution line shall cite file:line evidence read in the Story.
- **STEWRD-CAP-200 — Kept with a reason:** WHEN the build session keeps a row open, the build session shall add a dated `verified:` line citing its evidence and reason.
- **STEWRD-CAP-200 — Shared file:** IF a row's fix needs a shared file, THEN the build session shall write the change to the lane's proposals file.
- **STEWRD-CAP-200 — Other station:** IF a row's fix needs another station's code, THEN the build session shall keep the row open naming that station.
- **STEWRD-CAP-200 — Planning rows wait:** IF a row's location is under `_bmad-output/program-pyforge/`, THEN the build session shall leave that row unchanged.
- **STEWRD-CAP-200 — Stub-plan row:** WHEN the build starts, the build session shall add one open low row for the drain plan's refusal of a stub plan.
- **STEWRD-CAP-200 — Start count:** WHEN the build starts, the build session shall record the open rows' count by severity in the plan.
- **STEWRD-CAP-200 — Suites pass:** WHEN the Story is done, each of `pyforge-marshal-test` and `pyforge-marshal-live-test` shall exit 0 in the `pyforge-marshal` environment.
- **STEWRD-CAP-200 — Batches:** IF one build cannot hold every row, THEN the plan shall name the batch still open and its next row id.

## Invariants & Boundaries

- Must not change: a row's id, severity or body text above its status lines; a shared file (`pixi.toml`, `.github/**`, `.agents/**`, `_bmad/**` and the like); another station's code; a dated Dream entry; an archive copy.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| No silent row | each `### DW-marshal-139-...` row of the ledger | `status: resolved` with a `resolution:` line, or `status: open` with a dated `verified:` line | read the ledger; `pixi run -e pyforge-guild deferred-work-check` |
| Fixed in one commit | each fixed row | its fix commit's diff holds the code and the row's `fixed:` line | `git show <commit>` |
| Hunks pinned | the branch after each fix commit | exit 0 | `pixi run -e pyforge-guild pyforge steward preflight prove-rows --per-hunk` |
| Red first | each code fix | the new test fails with the fix reverted | the red run's command and exit code in the plan |
| Shared file | a row that needs a shared file | an entry in the lane's proposals file; the row kept open | read the proposals file |
| Suites pass | marshal's two suites | exit 0 | `pixi run -e pyforge-marshal pyforge-marshal-test` and `pixi run -e pyforge-marshal pyforge-marshal-live-test` |

Verify: no `### DW-marshal-139-...` row of the ledger reads `status: open` without a dated `verified:` line, and `pixi run -e pyforge-guild lint-types` exits 0.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-marshal-s-converted-history-passes-v7-s-rules/epic-marshal-s-converted-history-passes-v7-s-rules.md, section Description
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Capabilities (STEWRD-CAP-200)
- rulings — docs/dreams/pyforge-steward.md, entry of 2026-12-18 (rulings (dh) and (di))

## Notes

- ruling (dh): one triage Story per station, under its rewrite Epic
- ruling (di): every row, low ones included
- Counted 2026-12-18 on `main` at `7978755c61`: 147 Epic 139 rows read `status: open` (1 high, 28 medium, 118 low).
- Decision: 2026-12-18 — the lead's lane message adds the stub-plan row: the drain plan refuses a released ticket whose plan is a conversion stub with MRS-GATE-010; the row is moot once the 21 released Stories are built.

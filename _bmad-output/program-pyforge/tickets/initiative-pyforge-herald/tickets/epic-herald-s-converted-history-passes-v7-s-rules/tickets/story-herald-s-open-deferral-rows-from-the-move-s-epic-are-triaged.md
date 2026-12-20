---
id: 3
type: story
title: "herald's open deferral rows from the move's Epic are triaged"
parent: epic-herald-s-converted-history-passes-v7-s-rules
covers: [STEWRD-CAP-200]
okrs: []
invariants: []
created: '2026-12-19'
story: 75-3-herald-s-open-deferral-rows-from-the-move-s-epic-are-triaged
spec: spec-pyforge-herald
difficulty: 'medium'
surface: ["_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/deferred-work-ledger.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/tickets/epic-herald-s-converted-history-passes-v7-s-rules/tickets/tickets.toml", "scripts/deck_currency.py", "tests/scripts/test_deck_currency.py", "src/shared/packages/pyforge-herald/tests/meta/test_no_store_path_literals.py", "docs/map.yaml", "src/shared/packages/pyforge-herald/tests/meta/test_roadmap.py", "src/shared/packages/pyforge-herald/tests/meta/test_skf_skill_and_persona.py"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/deferred-work-ledger.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/tickets/epic-herald-s-converted-history-passes-v7-s-rules/epic-herald-s-converted-history-passes-v7-s-rules.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/marshal-policy.toml
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - scripts/deferred_work_check.py
  - docs/dreams/pyforge-steward.md
after: []
refined: true
hitl: false
risk: medium
---

# herald's open deferral rows from the move's Epic are triaged

## Description

Each row of herald's deferred-work ledger that the move's Epic 74 left open is fixed, closed as obsolete or retired on file:line evidence, or kept open with a written reason. This is herald's triage Story of the move's follow-ups (operator rulings 2026-12-18 (dh) and (di)).

## Requirements

- **STEWRD-CAP-200 — No silent row:** WHEN the Story is done, herald's ledger shall hold no Epic 74 row that reads `status: open` without a dated reason line.
- **STEWRD-CAP-200 — Fixed in one commit:** WHEN the build session fixes a row, the fix commit shall carry that row's `status: resolved` and its `fixed:` resolution line.
- **STEWRD-CAP-200 — Hunks pinned:** WHEN a fix commit is made, `prove-rows --per-hunk` shall exit 0 on the branch after it.
- **STEWRD-CAP-200 — Red first:** WHEN the build session fixes a row in code, the plan shall record the new test's red run without the fix.
- **STEWRD-CAP-200 — Closed on evidence:** WHEN the build session closes a row as obsolete or retired, its resolution line shall cite file:line evidence read in the Story.
- **STEWRD-CAP-200 — Kept with a reason:** WHEN the build session keeps a row open, the build session shall add a dated `verified:` line citing its evidence and reason.
- **STEWRD-CAP-200 — Shared file:** IF a row's fix needs a shared file, THEN the build session shall write the change to the lane's proposals file.
- **STEWRD-CAP-200 — Other station:** IF a row's fix needs another station's code, THEN the build session shall keep the row open naming that station.
- **STEWRD-CAP-200 — Story 74.6 pages:** IF a row's fix rewrites a dossier, deck or docs page, THEN the build session shall keep the row open for Story 74.6.
- **STEWRD-CAP-200 — Planning rows wait:** IF a row's location is under `_bmad-output/program-pyforge/`, THEN the build session shall leave that row unchanged.
- **STEWRD-CAP-200 — Start count:** WHEN the build starts, the build session shall record the open rows' count by severity in the plan.
- **STEWRD-CAP-200 — Suites pass:** WHEN the Story is done, `pyforge-herald-test` shall exit 0 in the `pyforge-herald` environment.
- **STEWRD-CAP-200 — Batches:** IF one build cannot hold every row, THEN the plan shall name the batch still open and its next row id.

## Invariants & Boundaries

- Must not change: a row's id, severity or body text above its status lines; a shared file (`pixi.toml`, `.github/**`, `.agents/**`, `_bmad/**` and the like); another station's code; a dated Dream entry; an archive copy.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| No silent row | each `### DW-herald-74-...` row of the ledger | `status: resolved` with a `resolution:` line, or `status: open` with a dated `verified:` line | read the ledger; `pixi run -e pyforge-guild deferred-work-check` |
| Fixed in one commit | each fixed row | its fix commit's diff holds the code and the row's `fixed:` line | `git show <commit>` |
| Hunks pinned | the branch after each fix commit | exit 0 | `pixi run -e pyforge-guild pyforge steward preflight prove-rows --per-hunk` |
| Red first | each code fix | the new test fails with the fix reverted | the red run's command and exit code in the plan |
| Shared file | a row that needs a shared file | an entry in the lane's proposals file; the row kept open | read the proposals file |
| Suites pass | herald's suites | exit 0 | `pixi run -e pyforge-herald pyforge-herald-test` |

Verify: no `### DW-herald-74-...` row of the ledger reads `status: open` without a dated `verified:` line, and `pixi run -e pyforge-guild lint-types` exits 0.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/tickets/epic-herald-s-converted-history-passes-v7-s-rules/epic-herald-s-converted-history-passes-v7-s-rules.md, section Description
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Capabilities (STEWRD-CAP-200)
- rulings — docs/dreams/pyforge-steward.md, entry of 2026-12-18 (rulings (dh) and (di))

## Notes

- ruling (dh): one triage Story per station, under its rewrite Epic
- ruling (di): every row, low ones included
- Counted 2026-12-18 on `main` at `7978755c61`: 19 Epic 74 rows read `status: open` (2 medium, 17 low).
- Decision: 2026-12-19 — the lead's lane message keeps open a row whose fix is the v7-present wording of a dossier, deck or docs page, with the reason "Story 74.6 rewrites this page", unless the fix is a one-line correction shown in the Story.

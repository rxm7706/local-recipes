---
title: "99.9: The CI pause dry-run test carries its own clock"
type: bugfix
ticket: 9
created: '2026-11-04'
status: done
baseline_revision: '9c04677719'
review_loop_iteration: 1
followup_review_recommended: false
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md
  - docs/dreams/pyforge-steward.md
  - src/shared/packages/pyforge-steward/tests/unit/test_ci_pause.py
deferred: []
declared_low_risk: true
---

<intent-contract>

## Intent

**Problem:** `test_main_pause_dry_run_no_live_gh` passes `--review-by 2026-11-01` through `main` and leaves `CiDeps.now` at
its default, the real clock. `run_pause` refuses a `review_by` in the past, so since 2026-11-02 the test exits 3
(`ci pause: refused — review_by 2026-11-01 is in the past`) and `pyforge-steward-live-test` is red on `main` with no code
change. The preflight of the parked EGM stories found it on 2026-11-04.

**Approach:** the test's `CiDeps` injects `now=lambda: datetime(2026, 10, 13, tzinfo=timezone.utc)`, the clock every sibling
test in the file already uses. `ci.py` does not move; the refusal stays. A `fix` under STEWRD-CAP-166: no CAP, no flag.

Ledger key: `99-9-the-ci-pause-dry-run-test-carries-its-own-clock`. Type / Effort / Deps: fix / XS / —.

## Acceptance Criteria

- **AC1 — The test holds its own clock.** `test_main_pause_dry_run_no_live_gh` passes on any calendar date, and its
  assertions do not change.
- **AC2 — The refusal stands.** `src/shared/packages/pyforge-steward/src/pyforge/steward/ci.py` does not change.
- **AC3 — Green.** `pixi run --frozen -e pyforge-steward pyforge-steward-live-test` passes.

## Boundaries & Constraints

- One test only; no other test, no runtime code.

## Binding

- spec-pyforge-steward STEWRD-CAP-166 (FR-39); Epic 99. The fix lands in the done epic (operator 2026-10-04) and at `done`, so
  `epic-99` stays `done`.

## Verification

```bash
pixi run --frozen -e pyforge-steward pyforge-steward-live-test
```

</intent-contract>

## Spec Change Log

- 2026-11-04: minted `done` from the preflight of the parked EGM stories, where the expired test blocked the merge bar;
  landed in that PR.

## Run results

- 2026-11-04: one `CiDeps` argument added; the full preflight of the landing PR records the lane.

## Review Triage Log

- 2026-11-04 — independent review (separate agent, read-only): clean. The injected `now` reaches the run through the patched `_production_deps`; assertions and `ci.py` are unchanged; every sibling `CiDeps` in the file injects `now`, so the epics block and the Dream entry hold.

## Criteria from v6 epics.md (Story 99.9)

As the operator landing any branch on or after a date a test names,
I want the `ci pause` dry-run test to read a fixed clock, as its sibling tests do,
So that `pyforge-steward-live-test` does not go red on `main` on a calendar date with no code change.

**Type:** fix • **Effort:** XS • **Deps:** — • **FR/AD:** spec-pyforge-steward STEWRD-CAP-166 (FR-39) • Dream 2026-11-04 (a test that reads the real clock expires) • landed with the parked EGM stories because its red blocks the merge bar
**Flag:** none (a fix, spec-feature-flag-governance Q1)
**Surface:** `src/shared/packages/pyforge-steward/tests/unit/test_ci_pause.py` (`test_main_pause_dry_run_no_live_gh`)
**Spec:** `planning-artifacts/specs/spec-99-9-the-ci-pause-dry-run-test-carries-its-own-clock.md`
**Given** `9c04677719`, where `test_main_pause_dry_run_no_live_gh` passes `--review-by 2026-11-01` through `main` with the real clock
**When** the suite runs after 2026-11-01
**Then** the test passes, because its `CiDeps` injects `now` at 2026-10-13 like every sibling test in the file
**And** `ci.py` does not change: a past `review_by` is still refused; `pixi run --frozen -e pyforge-steward pyforge-steward-live-test` green
**Status:** done

## Covers (v7 ids)

Added 2026-12-19 by steward Story 166.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `STEWRD-CAP-166`. Restored on the evidence of `archive-v6/epics.md` line 6606, the archived Story 99.9's `**FR/AD:**` field: spec-pyforge-steward CAP-166 (FR-39) • Dream 2026-11-04 (a test that reads the real clock expires) • landed with the parked EGM stories bec

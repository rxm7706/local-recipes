---
title: '117.21: The longest PR jobs run as parallel shards and jobs'
type: chore
ticket: 21
created: '2026-11-26'
status: done
story: 117-21-the-longest-pr-jobs-run-as-parallel-shards-and-jobs
spec: spec-pyforge-steward
difficulty: 'medium'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
surface:
  - '.github/workflows/pyforge-station-tests.yml'
  - '.github/workflows/detectors.yml'
  - 'docs/governance/ci-surfaces.yaml'
  - 'tests/durations/pyforge-herald.json'
  - 'tests/durations/pyforge-steward-live.json'
  - 'tests/durations/pyforge-marshal-live.json'
  - 'pixi.toml'
  - 'src/shared/packages/pyforge-doctor/tests/meta/test_preflight_mirrors_scripts_suite.py'
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md
  - docs/dreams/pyforge-steward.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** A PR that runs every workflow took 242 s (#2405), bound by `herald-live-test`'s two shards (181 and 204 s, of which 12 to 15 s install `uv` with `setup-uv` although `uv` is in herald's pixi environment) and the gate after them. A warm PR took 168 s (#2406), bound by `scripts-suite`, which runs four suites one after another. `marshal-live-test` is one job of 85 to 103 s of tests, and `steward-live-test`'s four shards are uneven (101, 86, 23 and 21 s).

**Approach:** Run `herald-live-test` as three `pytest-split` shards and drop its `setup-uv` step. Split `scripts-suite` into two jobs that run side by side: the stdlib-only suites in `pyforge-ci`, and the library suites in `pyforge-guild` and `pyforge-doctor`. Run `marshal-live-test` as two shards whose coverage reports the marshal gate merges. Measure the shard durations of herald, steward's and marshal's live halves again after the stories that move them (herald 59.1, steward 117.20).

Ledger key: `117-21-the-longest-pr-jobs-run-as-parallel-shards-and-jobs`.

### Living CAP citations

- spec-pyforge-steward STEWRD-CAP-175 / FR-49 (the preflight and a PR's CI answer within a measured budget; realized, no text change).
- spec-pyforge-steward STEWRD-CAP-166 (the CI surfaces registry: a job added is a registered surface; no text change).
- No AD moves.

## Boundaries & Constraints

**Always:**
- Read every verdict from its exit code, never through a pipe.
- Keep every step, task and environment a job runs; a split moves steps between jobs and drops none.
- Register every new job in `docs/governance/ci-surfaces.yaml` and render the gates.

**Never:**
- Never delete, skip or re-mark a test, lower a coverage floor, or weaken a lint, type or detector gate to gain time.
- Never narrow a trigger path or a `changes` output (ruling D4, Story 98.1).

## Acceptance Criteria

**Given** the PR jobs of #2405 and #2406
**When** herald's live half runs as three shards without `setup-uv`, `scripts-suite` as two jobs, and marshal's live half as two shards
**Then** a PR that runs every workflow finishes in under 150 s, and no job of a warm PR runs longer than 120 s

- **AC1 — The workflow meta-tests pass.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-steward pyforge-steward-live-test
  ```

- **AC2 — The CI surfaces registry renders unchanged.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-guild python scripts/ci_surface_gates.py --check
  ```

</intent-contract>

## Evidence (2026-11-26)

PR #2405 job steps: `herald-live-test (2)` checkout 12, setup-pixi 14, setup-uv 15, docs-site install 8, tests 148 s; `scripts-suite` (#2406, warm) checkout 24, setup-pixi 27, `pyforge-doctor-scripts-test` 45, aggregate 5, `scripts-lib-test` 54, `pyforge-deps-test` 10 s; `marshal-live-test` tests 85 to 103 s.

## Review round (2026-11-26)

The independent review found that herald's live task runs a second pytest over `tests/integration`, which a shard's `--splits 3` would split too: five tests, and `duration_based_chunks` can leave a group none, which exits 5. That step now passes `--splits 1 --group 1`. It also found nothing checks the `scripts-suite` matrix routing: doctor's mirror test now holds that every step's `if:` names one declared part and that part installs the step's environment, and a mutation case shows it reds a misspelt part.

CI is measured on this story's own PR run (its description records it).

## Criteria from v6 epics.md (Story 117.21)

As the operator landing a PR,
I want the jobs that bound a PR's CI to run as parallel shards and jobs,
So that a PR's CI waits on its slowest shard, not on suites in a row.

**Type:** chore • **Effort:** M • **Deps:** 117.10, 117.18, 117.20, herald 59.1 • **FR/AD:** spec-pyforge-steward STEWRD-CAP-175 / FR-49 (realized, no text change); STEWRD-CAP-166 (the CI surfaces registry); no AD moves
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `.github/workflows/pyforge-station-tests.yml`, `.github/workflows/detectors.yml`, `docs/governance/ci-surfaces.yaml`, `tests/durations/pyforge-herald.json`, `tests/durations/pyforge-steward-live.json`, `tests/durations/pyforge-marshal-live.json`
**Spec:** `planning-artifacts/specs/spec-117-21-the-longest-pr-jobs-run-as-parallel-shards-and-jobs.md`
**Given** a PR that runs every workflow took 242 s, bound by `herald-live-test`'s two shards (181 and 204 s, 12 to 15 s of each installing `uv`, which herald's pixi environment holds), and a warm PR 168 s, bound by `scripts-suite`'s four suites in a row; `marshal-live-test` is one job of 85 to 103 s of tests and `steward-live-test`'s shards are uneven (101, 86, 23 and 21 s)
**When** herald's live half runs as three shards without `setup-uv`, `scripts-suite` as two jobs side by side, marshal's live half as two shards whose coverage the gate merges, and the live halves' shard durations are measured again
**Then** a PR that runs every workflow finishes in under 150 s and no job of a warm PR runs longer than 120 s
**And** every step, task, environment and trigger path a job had is still run, each new job is a registered CI surface, and the workflow meta-tests pass
**Status:** done

## Covers (v7 ids)

Added 2026-12-19 by steward Story 166.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `STEWRD-REQ-48` (FR-49). Restored on the evidence of `archive-v6/epics.md` line 8171, the archived Story 117.21's `**FR/AD:**` field: spec-pyforge-steward CAP-175 / FR-49 (realized, no text change); CAP-166 (the CI surfaces registry); no AD moves

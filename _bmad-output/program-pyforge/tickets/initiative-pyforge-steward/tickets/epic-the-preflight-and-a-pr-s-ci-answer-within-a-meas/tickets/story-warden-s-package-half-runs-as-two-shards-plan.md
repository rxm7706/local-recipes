---
title: '117.38: Warden''s package half runs as two shards'
type: chore
ticket: 38
created: '2026-11-27'
status: done
story: 117-38-warden-s-package-half-runs-as-two-shards
spec: spec-pyforge-steward
difficulty: 'easy'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
surface:
  - '.github/workflows/pyforge-station-tests.yml'
  - 'tests/durations/pyforge-warden.json'
  - 'pixi.toml'
  - 'pixi.lock'
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - docs/dreams/pyforge-steward.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** `warden-test` is one job of 88 to 92 s, 55 to 65 s of it the suite (108 summed seconds on the runner). The other long station suites run in shards (Story 117.10).

**Approach:** run it as two shards, the way `steward-test` runs:
- a `group: [1, 2]` matrix, with `PYTEST_ADDOPTS: --splits 2 --group ${{ matrix.group }} --durations-path tests/durations/pyforge-warden.json`;
- the file written from the runner's times (Story 117.35);
- each shard renames and uploads its coverage report as `warden-unit-<group>`;
- the `pyforge-warden` feature declares `pytest-split = ">=0.11.0"`, as every other sharded suite's feature does; without it the first CI run failed both shards with `unrecognized arguments: --splits --group --durations-path` (exit 4). `pixi lock` at the pinned pixi 0.85.0 adds only `pytest-split` 0.11.0 to the `pyforge-warden` environment, and `environment.yaml` (the `build` environment's export) does not move;
- `warden-gate` reads `warden-unit*.json`, and so does its local twin, `pixi.toml`'s `pyforge-warden-coverage-gate`. The preflight matches the gate job's command to that task, and a command that no longer matches selects the lane on every branch (the steward and herald preflight-selection tests failed until it matched).

Ledger key: `117-38-warden-s-package-half-runs-as-two-shards`.

### Living CAP citations

- spec-pyforge-steward STEWRD-CAP-175 / FR-49 (realized, no text change).
- No AD moves.

## Boundaries & Constraints

**Always:**
- Every test runs, in exactly one shard; the gate judges both shards' reports with the live half's.

**Never:**
- Never change the local task: the preflight runs it unsharded.

## Acceptance Criteria

**Given** warden's package half
**When** it runs as two shards by the runner-timed file
**Then** each shard holds about half the suite, and `warden-gate` passes on the merged reports
**And** `tests/scripts/test_durations_files.py` finds the file the workflow names

- **AC1 — The durations-files test passes.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-ci python -m pytest tests/scripts/test_durations_files.py -q
  ```

- **AC2 — A dispatched run.** Expected: both `warden-test` shards and `warden-gate` pass.

</intent-contract>

## Result (2026-11-27)

Scored by the runner's times, the two shards hold 55 and 53 s of the suite's 108 summed seconds. Locally at four workers the two groups pass and hold all 2,544 tests (1,535 and 121, 745 and 143 across the task's two segments).

## Criteria from v6 epics.md (Story 117.38)

As the operator whose PR waits on warden's package half,
I want `warden-test` split in two as the other station suites are,
So that its one 88 to 92 s job becomes two shorter ones.

**Type:** chore • **Effort:** S • **Deps:** 117.35 • **FR/AD:** spec-pyforge-steward STEWRD-CAP-175 / FR-49 (realized, no text change); no AD moves
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `.github/workflows/pyforge-station-tests.yml` (`warden-test`, `warden-gate`), `tests/durations/pyforge-warden.json`, `pixi.toml` (`pyforge-warden-coverage-gate` reads `warden-unit*.json`, as the other sharded suites' gates do; the `pyforge-warden` feature declares `pytest-split`, as every other sharded suite's does), `pixi.lock` (`pytest-split` 0.11.0 joins the `pyforge-warden` environment, nothing else moves)
**Spec:** `planning-artifacts/specs/spec-117-38-warden-s-package-half-runs-as-two-shards.md`
**Given** `warden-test` is one job of 88 to 92 s, 55 to 65 s of it the suite, and every other long station suite runs in shards (Story 117.10)
**When** it runs as two shards by `tests/durations/pyforge-warden.json`, written from the runner's times, each shard uploading its own coverage report, and `warden-gate` and its local twin `pyforge-warden-coverage-gate` reading `warden-unit*.json`
**Then** scored by the runner's times each shard holds about 54 s of the suite's 108 summed seconds, and the gate merges both reports with the live half's
**And** the local preflight still runs the task unsharded
**Status:** done

## Covers (v7 ids)

Added 2026-12-19 by steward Story 166.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `STEWRD-REQ-48` (FR-49). Restored on the evidence of `archive-v6/epics.md` line 8444, the archived Story 117.38's `**FR/AD:**` field: spec-pyforge-steward CAP-175 / FR-49 (realized, no text change); no AD moves

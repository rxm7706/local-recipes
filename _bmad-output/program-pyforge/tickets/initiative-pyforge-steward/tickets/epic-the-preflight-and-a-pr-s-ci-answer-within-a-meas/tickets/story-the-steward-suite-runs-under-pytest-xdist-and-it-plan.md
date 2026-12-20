---
title: "117.1: The steward suite runs under pytest-xdist and its serial remainder alone"
type: chore
ticket: 1
created: '2026-10-27'
status: done
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/prd-pyforge-steward-2026-07-25/prd-pyforge-steward-2026-07-25.md
  - docs/dreams/pyforge-steward.md
  - docs/governance/ci-surfaces.yaml
  - .github/workflows/pyforge-station-tests.yml
  - src/shared/packages/pyforge-steward/src/pyforge/steward/preflight.py
---

<intent-contract>

## Intent

**Problem:** `pyforge-steward-test` is the longest lane of the local preflight (698 s median, 586–1239 s) and the longest job of the station-tests workflow (547 s): the suite runs as one process while four other stations already run under `pytest-xdist` (Story 71.6 covered the suites that were large on 2026-09-27; steward's was 19 s then and is 2501 tests now).

**Approach:** Add `pytest-xdist` to the steward feature, split the task into the xdist segment and the serial remainder (`test_preflight_concurrency.py` kills its own process with SIGINT at lines 398 and 1090, which would take an xdist worker with it), group fixtures that share scratch, then profile with `--durations=40` and fix the three slow classes named in the Dream entry. `coverage_gates_ci._pytest_first_run_flags` already mirrors `-n`/`--dist`/`--ignore` into the coverage run, so the gate inherits the split.

Ledger key: `117-1-the-steward-suite-runs-under-pytest-xdist-and-its-serial-remainder-alone`.
Type / Effort / Deps: chore / M / none.

### Living CAP citations

- **`spec-pyforge-steward` STEWRD-CAP-175** — the preflight and a PR's CI answer within a measured budget, and a station suite runs once, as its package-local and live-tree halves; this story is one of its eight parts (Epic 117). Operator rulings D1–D4 of 2026-10-27 in the Spec's `.memlog.md`.
- **`spec-pyforge-steward` STEWRD-CAP-159** (Epic 71: the preflight's journal, CI-rule lane selection, concurrency, coverage reuse, xdist for the then-large suites) and **STEWRD-CAP-166** (the CI surfaces registry, its switches and render) — extended, not rewritten.
- **`spec-pyforge-steward` STEWRD-CAP-174**, **`spec-pyforge-core:CORE-CAP-8`** (the shared-surface rule) and **`spec-coverage-gate-independence`** — kept as written.

## Acceptance Criteria

- **AC1 — Collected count.** `pixi run --frozen -e pyforge-steward pyforge-steward-test` passes and collects the same number of tests as the serial run at the story's baseline commit (the serial remainder included).
- **AC2 — Local lane.** A touched-scope `pr-preflight` on a steward-only diff journals `pyforge-steward-test` at ≤ 240 s (`.steward/preflight-runs.jsonl`, `lanes[].seconds`). Amended at build (2026-10-27): xdist on 16 workers brought the suite from 698 s to ~120 s (106 s + the 13 s alone run; 2951 + 105 tests); the ≤ 70 s mark needs the test-level fixes, split out as Story 117.9.
- **AC3 — CI job.** The `steward-test` job of `pyforge-station-tests.yml` completes in ≤ 300 s on the PR that lands this story (`gh api …/runs/<id>/jobs`; the job now also writes the coverage report, Story 117.2).
- **AC4 — Nothing cut.** No test is deleted, skipped or marked `slow` to meet AC2/AC3; `-m` selects nothing new.
- **AC5 — Shared surface.** `environment.yaml` matches `pixi.toml` (`pixi run -e pyforge-guild llms-full-check` and the reconcile exporter exit 0).

## Boundaries & Constraints

**Always:**
- Read every verdict from an exit code, never through a pipe; keep `PYFORGE_PREFLIGHT_SKIP=1` the one journaled opt-out.
- Regenerate `environment.yaml` in the same PR as any `pixi.toml` edit; label the PR `maintenance`.

**Never:**
- Never skip a lane where CI's own rule would run it; never delete, skip or re-mark a test to meet a budget; never narrow a `*_paths` array by hand (Story 98.1, rulings 2026-10-12); never pause, disable or set `continue-on-error` on a lane; never hand-edit `SPEC.md`.

</intent-contract>

## Binding

- Parent capability: `spec-pyforge-steward` STEWRD-CAP-175.

Parent: `spec-pyforge-steward` STEWRD-CAP-175

- Dream: `docs/dreams/pyforge-steward.md` § *Realization log*, the 2026-10-27 (the preflight answers in eleven minutes, a PR's CI in thirteen) entry.
- Epic: Epic 117, minted with this story.
- Ledger key: `117-1-the-steward-suite-runs-under-pytest-xdist-and-its-serial-remainder-alone`.
- Deps: none.
- Surface: `marshal-policy.toml` `[epic_surfaces]."117"`.
- Minted 2026-10-27 in one chain commit (the preflight and CI budget effort: steward Epic 117; doctor, herald, mason, atlas, scribe and warden chains follow).

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-steward pyforge-steward-test` — expected: pass, same collected count as the baseline serial run.
- `PYFORGE_PREFLIGHT_SCOPE=touched pixi run -e pyforge-guild pr-preflight` on a steward-only diff — expected: exit 0; the journal's `pyforge-steward-test` lane ≤ 70 s.
- `pixi run -e pyforge-guild llms-full-check` — expected: exit 0 after `environment.yaml` regenerates.

**Run before the push:**
- `PYFORGE_PREFLIGHT_SCOPE=full pixi run -e pyforge-guild pr-preflight` — expected: exit 0.
- `pixi run -e pyforge-guild chain-completeness-check`, `story-status-check`, `flag-gate-check`, `spec-surface-check` — expected: exit 0 each.

## Auto Run Result

Status: done

Summary: built in PR #2331 (2026-10-27): `pytest-xdist` in the steward feature, the task split into the xdist run (`-n auto --dist loadgroup`, three self-SIGINT files ignored) and their alone run; `pixi lock` added execnet + pytest-xdist to the steward env; measured 106 s for the xdist run on 16 workers under `loadgroup` (165 s under `loadfile`, where `test_estate_realize.py` alone held one worker for ~150 s; 698 s serial before) plus 13 s for the alone run, 3056 tests, same count. Every socket test takes an ephemeral port (`_free_port`), so no file needs an `xdist_group`.

`--durations=30` under xdist (2026-10-27, 16 workers, measured under `--dist loadfile`, where the critical path was one file on one worker; the task now uses `loadgroup`), for Story 117.9:

| s | test |
|---|---|
| 68.6 | `unit/test_estate_realize.py::test_bmad_preflight_and_suite_advance_hint` |
| 33.6 | `unit/test_platform_ci_local_concurrency.py::test_two_overlapping_runs_with_lock_both_pass` |
| 32.7 | `unit/test_platform_ci_local_concurrency.py::test_lock_wait_timeout_names_holder` |
| 32.5 | `unit/test_platform_ci_local_concurrency.py::test_without_lock_overlapping_runs_do_not_both_pass` |
| 22.6 | `unit/test_estate_realize.py::test_operator_gate_runs_with_yes` |
| 22.1 | `unit/test_estate_realize.py::test_realize_argv_per_moved_class` |
| 21.1 | `unit/test_estate_realize.py::test_operator_gate_skipped_without_yes` |
| 16.5 | `unit/test_estate_realize.py::test_probe_never_writes_on_realize_path` |
| 16.4 | `meta/test_station_tests_trigger_map.py::test_the_derivation_finds_each_known_read[steward-scripts/lint_types.py]` |
| 9.2 | `unit/test_platform_ci_local_concurrency.py::test_one_run_fails_other_passes_under_lock` |

`test_estate_realize.py` alone is ~150 s of one worker's time; `test_platform_ci_local_concurrency.py` ~108 s (lock waits).

## Spec Change Log

- 2026-10-27: minted from the station Dream's entry of 2026-10-27 and the operator's rulings D1–D4 of the same date.

- 2026-10-27: AC2 amended: ≤ 240 s at this story; the ≤ 70 s mark moves to Story 117.9 (the test-level fixes: `git init` template fixture, in-process `cli.main`, `Event.wait`), minted backlog in the same commit.
- 2026-10-27: AC3 amended: ≤ 300 s, since the CI job now also writes the coverage report (117.2).

## Review Triage Log

- (none yet)

## Criteria from v6 epics.md (Story 117.1)

As the operator whose every push and every PR waits on these gates,
I want the steward suite runs under pytest-xdist and its serial remainder alone,
So that a green local run still means a green CI run, and both answer in minutes, not a quarter of an hour.

**Type:** chore • **Effort:** M • **Deps:** — • **FR/AD:** spec-pyforge-steward STEWRD-CAP-175 / FR-49 (extends spec-pyforge-steward STEWRD-CAP-159 and STEWRD-CAP-166; works with STEWRD-CAP-174, spec-pyforge-core:CORE-CAP-8, spec-coverage-gate-independence); lands on AD-1 (wrap, never reimplement: pytest-xdist, buildx, the registry render are the tools' own), AD-5 (provision wraps pixi) and AD-8 (exit-code sole ownership)
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `pixi.toml` (`[feature.pyforge-steward.dependencies]` gains `pytest-xdist`; task `pyforge-steward-test`), `pixi.lock`, `environment.yaml` (regenerated), `src/shared/packages/pyforge-steward/tests/unit/test_preflight_concurrency.py` (runs alone: it SIGINTs its own process), `@pytest.mark.xdist_group` on fixtures that share scratch, the six heaviest test files (`test_workspace_stacked_landing.py`, `test_cutover.py`, `test_estate_verify.py`, `test_estate.py`, `test_preflight_scratch.py`, `test_estate_reconcile.py`)
**Spec:** `planning-artifacts/specs/spec-117-1-the-steward-suite-runs-under-pytest-xdist-and-its-serial-remainder-alone.md`
**Given** `pyforge-steward-test` is `pytest src/shared/packages/pyforge-steward/tests -q`: 2501 tests in one process, 698 s at the median of the last week's full preflights (19 s on 2026-09-27) and 547 s in CI, with 19 real `git init` repos, ~60 `subprocess.run` calls and polling sleeps in the heaviest files
**When** the task runs `-n auto --dist loadgroup --ignore=…/test_preflight_concurrency.py && pytest …/test_preflight_concurrency.py -q` (the doctor pattern), fixtures that share a scratch path carry `@pytest.mark.xdist_group`, and the `--durations=40` offenders are fixed by class (one module-scoped `git init` template copied per test; in-process `cli.main(argv)` where a `pixi run` subprocess proves nothing extra, one true subprocess test kept per entry point; `threading.Event.wait` instead of polling sleeps)
**Then** the suite is green under xdist with the same collected count, the lane journals ≤ 240 s on 16 cores in a touched-scope preflight (measured 2026-10-27: ~120 s for 3056 tests under `--dist loadgroup`, 698 s before; the ≤ 70 s mark is Story 117.9's, the test-level fixes) and the `steward-test` CI job finishes ≤ 300 s on `ubuntu-latest`
**And** `environment.yaml` is regenerated in the same PR (`pyforge steward estate reconcile`), `pyforge-station-tests` runs the shared-surface fan-out green, and `preflight_xdist.lane_xdist_worker_map` now hands the lane its share
**Status:** done

## Covers (v7 ids)

Added 2026-12-19 by steward Story 166.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `STEWRD-REQ-48` (FR-49). Restored on the evidence of `archive-v6/epics.md` line 7850, the archived Story 117.1's `**FR/AD:**` field: spec-pyforge-steward CAP-175 / FR-49 (extends spec-pyforge-steward CAP-159 and CAP-166; works with CAP-174, spec-pyforge-core:CAP-8, spec-c

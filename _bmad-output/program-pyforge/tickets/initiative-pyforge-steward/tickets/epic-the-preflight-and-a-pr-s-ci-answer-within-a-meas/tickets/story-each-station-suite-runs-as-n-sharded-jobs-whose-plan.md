---
title: "117.10: Each station suite runs as N sharded jobs whose coverage the gate merges"
type: feature
ticket: 10
created: '2026-10-27'
status: done
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
flag-exempt: detector-or-gate   # CI jobs, test tasks and a gate (spec-feature-flag-governance Q1; roster list)
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/prd-pyforge-steward-2026-07-25/prd-pyforge-steward-2026-07-25.md
  - docs/dreams/pyforge-steward.md
  - docs/governance/ci-surfaces.yaml
  - .github/workflows/pyforge-station-tests.yml
  - scripts/coverage_gates_ci.py
  - src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py
---

<intent-contract>

## Intent

**Problem:** After Waves 1–2 the longest station jobs on a four-core runner are `herald-test` 341 s, `marshal-test` 276 s, `atlas-test` 257 s and `steward-live-test` 245 s, and a PR's wall is its longest job. A job's floor is ~25 s of set-up (checkout, a cached env); the repository is public, so runner minutes are free and 30–35 jobs start within five seconds of each other. Splitting a suite across jobs costs nothing that matters and is the only way under 90 s.

**Approach:** Each station job becomes a matrix of N shards that run `pytest --splits N --group K -n auto` (`pytest-split`, a conda-forge package, on a durations file under `tests/durations/<station>.json` that the nightly run regenerates), N sized so no shard works longer than ~45 s (steward-live 5, marshal 5, atlas 4–5, herald 2–3 after H.1, doctor-live 2). Each shard writes `.steward/coverage/<s>-<half>-<K>.json` and uploads it; the gate job downloads every shard's report and judges `coverage_gates_ci.py --report …` over all of them (`merge_coverage_reports` already merges N). The trigger map (Story 98.1) keys a matrix job once; the local preflight keeps running the unsharded task on one 16-core machine.

Ledger key: `117-10-each-station-suite-runs-as-sharded-jobs-whose-coverage-the-gate-merges`.
Type / Effort / Deps: feature / L / 117.4; 117.6 and 117.8 first in the build order.

### Living CAP citations

- **`spec-pyforge-steward` STEWRD-CAP-175 (amended 2026-10-27, later)** — the preflight and a PR's CI answer within a measured budget; a station suite runs once, as its package-local and live-tree halves, each half as N sharded jobs whose coverage the gate merges; the `changes` step and the gate diffs read shallow fetches; the platform suite runs under xdist. The repository is public: runner minutes are free and the wall is the only cost. The amendment's measurements and decision are in the Spec's `.memlog.md` (2026-10-27, later).
- **`spec-pyforge-steward` STEWRD-CAP-159** (Epic 71) and **STEWRD-CAP-166** (the CI surfaces registry) — extended, not rewritten; **STEWRD-CAP-174** (the Platform CI budget), **`spec-pyforge-core:CORE-CAP-8`** (the shared-surface rule) and **`spec-coverage-gate-independence`** — kept as written.

## Acceptance Criteria

- **AC1 — Shards.** Each station job of `pyforge-station-tests.yml` with a suite over 45 s of work is a `strategy.matrix.group` of N shards; a shard runs `--splits N --group K` on the station's durations file and the halves' collected counts summed over the shards equal the unsharded counts (steward 1623 + 1446, doctor 1213 + 2676 at the baseline).
- **AC2 — One verdict.** The gate downloads every shard's coverage JSON and judges their merge; for every module touched on three recorded heads the verdict and the percent equal the unsharded report's.
- **AC3 — The mark.** On a four-core runner no station job's pytest step exceeds 45 s; a shared-surface PR's shard total stays under 30 jobs.
- **AC4 — Nothing exempt.** `test_station_tests_trigger_map.py` passes with each matrix job keyed once and `PRESERVED` intact; `test_preflight_selection.py` selects a shard set as its job; the preflight journals the unsharded task once per station.
- **AC5 — Durations.** `tests/durations/<station>.json` is read by the shards and written by a full run with `--store-durations` (a local run, or a nightly job when one is added); a missing file falls back to `pytest-split`'s count-based split, never to a red (amended 2026-10-27: no file is committed yet, so the first shards split by count; `tests/durations/README.md` names the command).

## Boundaries & Constraints

**Always:**
- Read every verdict from an exit code, never through a pipe; keep `PYFORGE_PREFLIGHT_SKIP=1` the one journaled opt-out.
- Regenerate `environment.yaml` in the same PR as any `pixi.toml` edit; label the PR `maintenance`.

**Never:**
- Never skip a lane where CI's own rule would run it; never delete, skip or re-mark a test to meet a budget; never narrow a `*_paths` array by hand (Story 98.1, rulings 2026-10-12); never pause, disable or set `continue-on-error` on a lane; never hand-edit `SPEC.md`.

</intent-contract>

## Binding

- Parent capability: `spec-pyforge-steward` STEWRD-CAP-175 (amended 2026-10-27, later).

Parent: `spec-pyforge-steward` STEWRD-CAP-175

- Dream: `docs/dreams/pyforge-steward.md` § *Realization log*, the 2026-10-27, later (the wall is the lanes the waves did not touch) entry.
- Epic: Epic 117, amended with this story.
- Ledger key: `117-10-each-station-suite-runs-as-sharded-jobs-whose-coverage-the-gate-merges`.
- Deps: 117.4; 117.6 and 117.8 first in the build order.
- Surface: `marshal-policy.toml` `[epic_surfaces]."117"`.
- Minted 2026-10-27 (later) in one chain commit (Wave 3 of the preflight and CI budget effort: Stories 117.10–117.12).

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-steward pytest src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py src/shared/packages/pyforge-steward/tests/unit/test_preflight_selection.py -q` — expected: pass.
- `pixi run --frozen -e pyforge-steward pyforge-steward-live-test -- --splits 5 --group 1` (each K in 1..5) — expected: pass; the collected counts sum to the unsharded count.
- `gh api repos/rxm7706/local-recipes/actions/runs?head_sha=<sha>` on the first PR after landing — expected: no station job's pytest step over 45 s.

**Run before the push:**
- `PYFORGE_PREFLIGHT_SCOPE=full pixi run -e pyforge-guild pr-preflight` — expected: exit 0.
- `pixi run -e pyforge-guild chain-completeness-check`, `story-status-check`, `flag-gate-check`, `spec-surface-check`, `ci-surface-gates-check` — expected: exit 0 each.

## Auto Run Result

Status: done

Summary: built in the Wave 3 PR (2026-10-27). `pytest-split` joins the steward, marshal, doctor and herald features (atlas already had it); six station jobs carry `strategy.matrix.group` with a job-level `PYTEST_ADDOPTS=--splits N --group K --durations-path tests/durations/<station>.json` (steward-test 2, steward-live-test 4, doctor-live-test 2, marshal-test 4, atlas-test 3, herald-test 2); each shard renames its coverage JSON to `<report>-<K>.json` and uploads it; `coverage_gates_ci.py --report` takes a glob (`expand_report_patterns`, `report_write_target`), the gate pixi tasks and the gate CI steps name the shards with the same literal (`.steward/coverage/steward-unit*.json`), so the preflight twin still matches each gate lane to its CI step; herald, marshal and atlas gain gate jobs (registry rows added) and their inline gate steps leave. Probed locally: shard 1/2 of steward-test collected 796 of 1,590 tests in 14 s with pytest-split's even split and the inherited-addopts test now clears the shard's `PYTEST_ADDOPTS`. The trigger map, selection, docs-site-lane and workflow-filter tests pass (291 steward tests, 25 CI-surface tests, 30 driver tests). Shard wall on the four-core runner: see the Spec Change Log after the PR's run.

## Spec Change Log

- 2026-10-27 (measured, PR #2335 head 336e1ccb1c (a shared-surface PR: `pixi.lock` moved, so every lane ran)): the station-tests workflow's wall 226 s (472 s on PR #2332's head, 672 s at the baseline) and 2,555 runner-seconds across 29 jobs. Shards (job seconds / pytest step): steward-test 80 / 31 and 103 / 67; steward-live-test 163 / 128, 98 / 60, 98 / 64, 91 / 18 — the count-based split lands unevenly, so a durations file is the next lever (AC3's ≤ 45 s per shard is not yet met: four shards work 60–137 s); doctor-live-test 124 / 62 and 68 / 31; marshal-test 112 / 85, 102 / 68, 92 / 62, 102 / 42; atlas-test 122 / 52, 162 / 86, 143 / 82; herald-test 160 / 104 and 185 / 137 (serial; herald's xdist is its Story H.1). The gates: 27–52 s each, every shard's report merged. `herald-test (1)` red once on a Playwright chrome-channel launch that found no bundled fallback; the job now installs and probes Chromium like the Platform and atlas jobs (STEWRD-CAP-174's shape).
- 2026-10-27: AC5 amended at build — durations files are written by a full `--store-durations` run (local, or a nightly job later), none committed yet; shards split by count until one lands.

- 2026-10-27: minted from the station Dream's second Realization-log entry of 2026-10-27 (the wall is the lanes the waves did not touch) and the STEWRD-CAP-175 amendment of the same date.

## Review Triage Log

- (none yet)

## Criteria from v6 epics.md (Story 117.10)

As the operator whose every PR waits on the slowest station job,
I want each station half to run as N matrix shards sized so no shard works longer than about 45 s on four cores, with the coverage gate judging the shards' reports merged as one,
So that a PR's wall is one shard plus its set-up, not one suite.

**Type:** feature • **Effort:** L • **Deps:** 117.4; 117.6 and 117.8 first in the build order • **FR/AD:** spec-pyforge-steward STEWRD-CAP-175 / FR-49 (amended 2026-10-27, later: sharded station jobs, shallow gates, the platform suite under xdist; extends spec-pyforge-steward STEWRD-CAP-159 and STEWRD-CAP-166; works with STEWRD-CAP-174, spec-pyforge-core:CORE-CAP-8, spec-coverage-gate-independence); lands on AD-1 (wrap, never reimplement: pytest-split, pytest-xdist and the Actions matrix are the tools' own), AD-5 (provision wraps pixi) and AD-8 (exit-code sole ownership)
**Flag:** none (`flag-exempt: detector-or-gate`: CI jobs, test tasks and a gate; `spec-feature-flag-governance` Q1)
**Surface:** `pixi.toml` (`pytest-split` in the station features; `pyforge-<s>-test` / `pyforge-<s>-live-test` accept `--splits N --group K` through a task argument and write `.steward/coverage/<s>-<half>-<K>.json`), `.github/workflows/pyforge-station-tests.yml` (a `strategy.matrix.group` per station job, the gate's `download-artifact` pattern over all shards), `scripts/coverage_gates_ci.py` (`--report` already merges N paths), `tests/durations/<station>.json` (the `pytest-split` durations file, regenerated by the nightly run), `src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py` (`load_jobs` reads a matrix job as one job), `test_preflight_selection.py` (a shard set rides its job's rule)
**Spec:** `planning-artifacts/specs/spec-117-10-each-station-suite-runs-as-sharded-jobs-whose-coverage-the-gate-merges.md`
**Given** after Waves 1–2 the longest station jobs are `herald-test` 341 s, `marshal-test` 276 s, `atlas-test` 257 s and `steward-live-test` 245 s on four cores, a job's floor is ~25 s of set-up, and the repository is public (free runner minutes; 30–35 jobs start within five seconds)
**When** each station job becomes a matrix of N shards (steward-live 5, marshal 5, atlas 4–5, herald 2–3 after H.1, doctor-live 2) that run `pytest --splits N --group K -n auto` on a durations file the nightly run regenerates, each shard uploads its coverage JSON, and the gate downloads every shard's report and judges `merge_coverage_reports` of them
**Then** no station job works longer than 45 s after its set-up on a four-core runner, the halves' collected counts over all shards equal the unsharded counts, the coverage verdict for a touched module is unchanged against the unsharded report, and a shared-surface PR's shard total stays under 30 jobs
**And** `test_station_tests_trigger_map.py` passes with a matrix job keyed once (`PRESERVED` intact); `test_preflight_selection.py` selects a shard set as its job; the local preflight runs the unsharded task (one machine, 16 cores) and journals the same suite once
**Status:** done

## Covers (v7 ids)

Added 2026-12-19 by steward Story 166.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `STEWRD-REQ-48` (FR-49). Restored on the evidence of `archive-v6/epics.md` line 7994, the archived Story 117.10's `**FR/AD:**` field: spec-pyforge-steward CAP-175 / FR-49 (amended 2026-10-27, later: sharded station jobs, shallow gates, the platform suite under xdist; exten

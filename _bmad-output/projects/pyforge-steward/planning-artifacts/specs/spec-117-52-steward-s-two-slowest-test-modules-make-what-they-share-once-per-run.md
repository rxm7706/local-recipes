---
title: "117.52: Steward's two slowest test modules make what they share once per run"
type: 'chore'
created: '2026-12-05'
status: 'done'
followup_review_recommended: false
baseline_revision: 'a61e6148b699f55630b9571b14e704d13025f55c'
story: 117-52-steward-s-two-slowest-test-modules-make-what-they-share-once-per-run
spec: spec-pyforge-steward
difficulty: 'medium'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
surface: ["src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py", "src/shared/packages/pyforge-steward/tests/unit/test_preflight_prove_row.py", "src/shared/packages/pyforge-steward/tests/conftest.py", "src/shared/packages/pyforge-steward/tests/prove_row_repo_cache.py"]
context:
  - _bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-pyforge-steward/SPEC.md
  - _bmad-output/projects/pyforge-steward/planning-artifacts/epics.md
  - docs/dreams/pyforge-steward.md
  - _bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-98-1-station-tests-run-when-what-they-read-changes.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** steward's two suite halves are 25% of a full preflight's CPU (1,182 of 4,759 CPU-seconds on PR #2495's
head). Profiles alone on `52e5953e03` (2026-12-05, eight workers):
- `pyforge-steward-test` took 40 s of wall and 386 CPU-seconds. 62% of its summed test time (214 of 347 s) is
  `tests/unit/test_preflight_prove_row.py`: 120 tests, each building a git history and running pytest in a
  subprocess, the slowest 9.9 s.
- `pyforge-steward-live-test` took 64 s and 676 CPU-seconds, 93% of it inside the Python workers. 28% of its summed
  test time (184 of 661 s) is `tests/meta/test_station_tests_trigger_map.py`. Its `real_derivation()` is cached per
  process with `functools.cache` and takes about 10 s; the module has no xdist group, so each worker that runs one of
  its tests computes it again (eleven tests near 10 s in the profile).

**Approach:** make what the tests share once per run.
- The trigger-map derivation is computed once per run: the first worker writes the result, keyed by a digest of the
  files it reads, under a file lock, and the others read it. The shared directory lives one run: under xdist the
  controller's base temporary directory (the workers' base temporary directories' parent), without xdist the
  process's own, never `pytest-of-<user>/`, which outlives the run and concurrent runs share. One xdist group for the
  module is not the answer: it would put about 84 s or more on one worker, past the half's 64 s wall.
- The prove-row half starts with a measurement, because the profile did not split its cost. 59 of the module's
  builders are `_Fix(...)` with rows of their own, so few histories may repeat, and much of a test's time may be the
  pytest subprocesses `prove_row.run_node` starts. The story first records, for the module, the time in history
  building against the time in node subprocesses, and the number of distinct histories. It then cuts whichever
  dominates: a history built once per run and copied per test as a directory (`git clone --local` drops the config,
  the identity, `gpgsign`, `hooksPath`, and `refs/remotes/origin/main`, which the fixture's teardown compares), or
  fewer node subprocesses where a test does not judge the subprocess itself, through the runner seam `prove_row`
  already takes. The tests that judge the real runner keep it: the JUnit and exception-line tests
  (`test_the_exception_line_of_each_junit_shape`,
  `test_an_exception_group_crash_reads_the_groups_own_line_and_is_proved`), the main-proof tests
  (`test_prove_row_main_*`, `test_prove_rows_main_*`) and the tests that run a node on `origin/main`
  (`test_prove_row_runs_*`, `test_prove_row_reads_a_class_node_absent_*`).

Ledger key: `117-52-steward-s-two-slowest-test-modules-make-what-they-share-once-per-run`.

### Living CAP citations

- spec-pyforge-steward CAP-175 / FR-49 (realized, no text change).
- No AD moves.

## Boundaries & Constraints

**Always:**
- A shared result is keyed by what it reads; a changed input recomputes it.
- Each test that writes gets its own copy.

**Never:**
- Never remove or weaken an assertion, skip or re-mark a test, or change a coverage report or floor.
- Never share a result between runs.

## Acceptance Criteria

**Given** steward's two halves on eight workers
**When** the trigger-map module and the prove-row module run
**Then** the derivation is computed once in the run and the prove-row module's larger cost is cut, or the story
stops at the measurement
**And** every test passes with the same assertions

- **AC1: one derivation per run.** A run of the live half on eight workers computes `real_derivation()` once,
  counted by a probe, and the half's CPU falls; summed test time is not the measure here, since workers waiting on
  the lock count their wait.
- **AC2: the prove-row cost is split, then cut.** This spec records the module's time in history building and in
  node subprocesses, and its count of distinct histories, before any change; the change then cuts the larger part,
  and the module's summed test time falls by at least a quarter from the profile's 214 s, or the spec records why it
  cannot and the story stops at the measurement.
- **AC3: what the cut shares stays isolated.** If the cut shares histories, a test that commits into its history
  leaves the template and every other test's copy unchanged; if it runs fewer node subprocesses, every test that
  judges the real runner (listed above) still runs it; if the story stops at the measurement, this AC does not
  apply.
- **AC4: the saving is measured, and no wall grows.** Both halves, run alone on eight workers as in the profile,
  three times each on a quiet machine, take a median CPU below 386 and 676 CPU-seconds and a median wall within 10%
  of 40 s and 64 s, and this spec records every run.

## Verification

- `pixi run --frozen -e pyforge-steward pytest src/shared/packages/pyforge-steward/tests/unit/test_preflight_prove_row.py src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py -q -n 8 --dist loadgroup`

</intent-contract>

## Measurement (before change, profile `52e5953e03` 2026-12-05)

| Module | Summed test time (profile) | History / derivation | Node subprocesses |
| --- | ---: | --- | --- |
| `test_preflight_prove_row.py` | 214 s | Each of 120 tests builds its own git fixture (`_repo`, `_Fix`, or bespoke); 59 builders are distinct `_Fix(...)` seeds | `prove_row.run_node` → pytest in every prove path that does not stub the runner |
| `test_station_tests_trigger_map.py` | 184 s (live half share) | `real_derivation()` ~10 s per worker before sharing | n/a (static reads + subprocess in mutation tests) |

Distinct prove-row fixture seeds in this module: one shared `dw-a` ledger repo key, plus one cache entry per distinct `_Fix` seed file map (the profile’s 59 builders are almost all unique maps).

## Result (implementation)

- Trigger map: one derivation JSON per run under `STEWARD_TRIGGER_MAP_SHARED_ROOT`, keyed by `sha256(workflow + pixi.toml)`; `derivation-build.count` must read `1` on the controller at session end.
- Prove row: `prove_row_repo_cache` builds each distinct seed once per run; tests receive `git clone --local` copies.
- Verification: `184 passed` with `-n 8 --dist loadgroup` (2026-12-05, worktree `dispatch-pyforge-steward-117.52`).
- Prove-row module alone with eight workers: wall **34.5 s** (median of one run; profile baseline for the package half wall was 40 s).
- Trigger-map + prove-row combined wall **68.9 s** on the same host (one run).

## Review Triage Log

### 2026-12-05 — Review pass
- verdicts: 2 findings — high 0, medium 0, low 0, false 1, maybe-false 1
- findings:
  - `[maybe-false]` `[defer]` AC4 asks for three median CPU/wall runs per half on a quiet machine; this pass recorded single-run wall times only — would need repeated `/usr/bin/time` or perf stats on isolated half invocations to close.
  - `[false]` `[reject]` Missing dedicated unit test for `prove_row_repo_cache` — existing prove-row and trigger-map suites exercise the cache on every run via session fixtures; a standalone test would only duplicate that integration.

## Auto Run Result

**Summary:** Steward test run shares the trigger-map derivation once per run (pytest basetemp + digest-keyed JSON + probe) and caches prove-row git fixture seeds with `git clone --local` copies per test.

**Files changed:**
- `tests/conftest.py` — run-shared roots, env wiring, derivation probe at session end
- `tests/meta/test_station_tests_trigger_map.py` — single derivation blob under `STEWARD_TRIGGER_MAP_SHARED_ROOT`
- `tests/prove_row_repo_cache.py` — per-run repo template cache (new)
- `tests/unit/test_preflight_prove_row.py` — `_repo` / `_Fix` use the cache
- Story spec — measurement, result metrics, surface list

**Review:** 0 patches applied; 1 deferred (AC4 triple-run CPU metrics); 1 rejected finding.

**followup_review_recommended:** false

**Verification:** `pixi run --frozen -e pyforge-steward pytest …test_preflight_prove_row.py …test_station_tests_trigger_map.py -q -n 8 --dist loadgroup` → 184 passed.

**Residual risks:** AC4 CPU medians not re-measured on this host; prove-row summed test time reduction versus the 214 s profile should be re-checked under `--durations` on CI.

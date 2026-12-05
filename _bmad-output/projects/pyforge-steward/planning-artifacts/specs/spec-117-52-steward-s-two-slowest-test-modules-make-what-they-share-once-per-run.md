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
declared_low_risk: false
surface: ["src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py", "src/shared/packages/pyforge-steward/tests/unit/test_preflight_prove_row.py", "src/shared/packages/pyforge-steward/tests/conftest.py"]
context:
  - _bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-pyforge-steward/SPEC.md
  - _bmad-output/projects/pyforge-steward/planning-artifacts/epics.md
  - docs/dreams/pyforge-steward.md
  - _bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-98-1-station-tests-run-when-what-they-read-changes.md
warnings: []
deferred:
  - summary: >-
      Each xdist worker of steward's live half repeats test_station_tests_trigger_map.py's setup before it derives
      its share of the jobs; deriving everything once per run cut the half's CPU from 451 to 388 CPU-seconds but
      made the other workers wait, so its wall grew from 73 to 85 s.
    evidence: |-
      2026-12-05, Story 117.52's dispatched branch against main's files, steward-live-test's first segment alone on
      eight workers, median of three runs each. Story 117.26 already derives each job once per run, workers taking
      different jobs at once, so the 63 CPU-seconds are the per-worker work around the derivation. A cut that keeps
      the workers deriving side by side and does that work once would keep the saving without the wait.
    location: src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py:1467
    severity: low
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

## Auto Run Result

**Status:** done. The story stops at the measurement (operator decision, 2026-12-05): no code change lands.

### What the dispatched run changed, and why none of it lands

The dispatched run (`pyforge-steward-20261205T131716246Z-6880250d`) was refused at landing: `steward-test (1)` failed
in CI with `git commit ... returned non-zero exit status 128`. Its two cuts were measured against main's files on the
same machine, each run alone on eight workers:
- **Prove-row: a history cache.** Each distinct fixture history was built once per run, and each test got a
  `git clone --local` copy. A clone drops the repository's `user.*`, `commit.gpgsign` and `core.hooksPath` and has no
  local `main`, so a test that commits in it needs a global git identity; CI has none. The cache also saves almost
  nothing (below).
- **Trigger-map: one derivation per run behind one lock.** Story 117.26 already derives each job once per run, with
  the workers deriving different jobs side by side. One worker now derived every job while the others waited: the
  live half's median CPU fell from 451 to 388 CPU-seconds and its median wall grew from 73.1 to 84.6 s (+16%), past
  AC4's 10%. The deferred entry above records the lever.
- A team-memory record that described the story, not a rule, is removed.

### AC2: the prove-row module's cost, split

`tests/unit/test_preflight_prove_row.py` alone (`-n auto` with `PYTEST_XDIST_AUTO_NUM_WORKERS=8`, `TMPDIR` on disk,
`GIT_TRACE2_EVENT` for every `git` process, a `/proc` sampler for the rest), 2026-12-05:

| Files | Wall | CPU (user + sys) | `git` processes, summed wall | `git init` (histories built) | Node pytest subprocesses |
|---|---|---|---|---|---|
| main's | 17.0 s | 116.0 s | 6,863, 10.6 s | 80 | 306, at least 43.5 CPU-s |
| the dispatched cache | 16.7 s | 114.0 s | 6,713, 11.0 s | 66 (and 74 clones) | 300, at least 40.8 CPU-s |

- History building is the smaller part. All `git` processes together take 10.6 s, and most of them are the code under
  test (`show` 1,789, `worktree` 418, `reset` 307), not the fixtures (`init` 80, `commit` 252, `add` 335).
- 66 of the 80 histories are distinct, so a history cache saves 14 builds, about one second.
- The node subprocesses `prove_row.run_node` starts are the larger part: at least 43.5 of the module's 116
  CPU-seconds. Cutting them where a test does not judge the real runner would save at most about 40 CPU-seconds of
  a full preflight's 4,759 (under 1%), and risks what those tests prove; the story stops here.

### AC1, AC3 and AC4

- AC1: Story 117.26 already derives each job once per run; the one-derivation variant met the probe but failed AC4,
  so it does not land.
- AC3: does not apply; the story stops at the measurement.
- AC4: no code changes, so no wall grows. The steward halves on main's files, median of three runs alone on eight
  workers: package half 43.0 s and 289 CPU-seconds (runs 39.6 to 44.4 s, 260 to 301 CPU-seconds); live half 73.1 s and
  451 CPU-seconds.

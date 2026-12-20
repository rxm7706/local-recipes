---
title: "117.52: Steward's two slowest test modules make what they share once per run"
type: chore
ticket: 52
created: '2026-12-05'
status: done
followup_review_recommended: false
baseline_revision: 'a61e6148b699f55630b9571b14e704d13025f55c'
story: 117-52-steward-s-two-slowest-test-modules-make-what-they-share-once-per-run
spec: spec-pyforge-steward
difficulty: 'medium'
review_loop_iteration: 0
declared_low_risk: false
surface: ["src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py", "src/shared/packages/pyforge-steward/tests/unit/test_preflight_prove_row.py", "src/shared/packages/pyforge-steward/tests/conftest.py"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md
  - docs/dreams/pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-station-tests-run-when-what-they-read-changes/tickets/story-station-tests-run-when-what-they-read-changes-plan.md
warnings: []
deferred:
  - summary: >-
      Deriving test_station_tests_trigger_map.py's job reads once per run behind one lock cut the CPU of
      steward-live-test's xdist segment from 451 to 388 CPU-seconds, but the other workers waited while one derived,
      so the segment's wall grew from 73 to 85 s.
    evidence: |-
      2026-12-05, Story 117.52's dispatched branch against main's files, steward-live-test's first segment alone on
      eight workers, median of three runs each. Story 117.26 already derives each job once per run, workers taking
      different jobs at once. Where the 63 CPU-seconds went is not measured; the likely source (inferred, not shown)
      is what each deriving worker builds for itself, such as the module's per-process functools.cache helpers, or
      less contention. A cut that keeps the workers deriving side by side and builds that once would keep the saving
      without the wait.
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

- spec-pyforge-steward STEWRD-CAP-175 / FR-49 (realized, no text change).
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

Every figure below is one of the two xdist segments the steward tasks run first (`tests/unit` and `tests/meta`, under
`-m "not slow and not live_tree"` or `-m "live_tree and not slow"`), alone on eight workers
(`PYTEST_XDIST_AUTO_NUM_WORKERS=8`), `TMPDIR` on disk, as the profile behind this spec measured them: its 40 s and 386
CPU-seconds (package half, 2,697 tests) and 64 s and 676 CPU-seconds (live half, 2,091 tests) are those segments. CPU
is user plus system time of the whole process tree.

### What the dispatched run changed, and why none of it lands

The dispatched run (`pyforge-steward-20261205T131716246Z-6880250d`) was refused at landing: `steward-test (1)` failed
in CI with `git commit ... returned non-zero exit status 128`. Its two cuts, against main's files on the same machine
the same day:
- **Prove-row: a history cache.** Each distinct fixture history was built once per run, and each test got a
  `git clone --local` copy. A clone drops the repository's `user.*`, `commit.gpgsign` and `core.hooksPath` and has no
  local `main`, so a test that commits in it needs a global git identity; CI has none. Measured alone, the module took
  the same time with the cache as without it (below).
- **Trigger-map: one derivation per run behind one lock.** Story 117.26 already derives each job once per run, with
  the workers deriving different jobs side by side. In the variant one worker derived every job while the others
  waited. Against main's files the same day, the live segment's median CPU fell from 451 to 388 CPU-seconds (−14%)
  and its median wall grew from 73.1 to 84.6 s (+16%), past AC4's 10%; against the profile's 64 s it is +32%. The
  deferred entry above records the lever; where the saved CPU came from is not measured.
- A team-memory record that described the story, not a rule, is removed.

| Segment | Files | Runs: wall, CPU | Median |
|---|---|---|---|
| package | main's | 39.6 s, 259.7; 44.4 s, 301.2; 43.0 s, 289.0 | 43.0 s, 289.0 CPU-s |
| package | dispatched | 36.4 s, 231.9; 38.4 s, 250.1; 40.6 s, 255.5 | 38.4 s, 250.1 CPU-s |
| live | main's | 68.3 s, 429.9; 73.1 s, 451.4; 76.4 s, 492.9 | 73.1 s, 451.4 CPU-s |
| live | dispatched | 81.0 s, 361.0; 84.6 s, 388.3; 87.6 s, 403.0 | 84.6 s, 388.3 CPU-s |

The package segment's lower figures with the dispatched files are not the prove-row cache's doing: the module alone
(below) took the same time either way, and main's three runs spread over 42 CPU-seconds.

### AC2: the prove-row module's cost, split

`tests/unit/test_preflight_prove_row.py` alone, with `GIT_TRACE2_EVENT` logging every `git` process and a `/proc`
sampler for the rest, 2026-12-05:

| Files | Wall | CPU | Summed test time | `git` processes (their summed wall time) | `git init` (histories built) | Node pytest subprocesses (CPU, a lower bound: the sampler misses short processes) |
|---|---|---|---|---|---|---|
| main's | 17.0 s | 116.0 s | 110.7 s | 6,863 (10.6 s) | 80 | 306 (at least 43.5 s) |
| the dispatched cache | 16.7 s | 114.0 s | 109.7 s | 6,713 (11.0 s) | 66, and 74 clones | 300 (at least 40.8 s) |

- History building is the smaller part. All `git` processes together run for 10.6 s, and most of them are the code
  under test (`show` 1,789, `worktree` 418, `reset` 307), not the fixtures (`init` 80, `commit` 252, `add` 335). 66
  of the 80 histories are distinct; the cache's module CPU, wall and summed test time differ from main's by under 2%.
- The node subprocesses `prove_row.run_node` starts (`pixi run ... python -m pytest`) are the larger part: at least
  43.5 of the module's 116 CPU-seconds. Cutting them where a test does not judge the real runner was not tried, so
  this record does not show that a quarter cut is impossible. The story stops by operator decision: the whole module
  is 116 CPU-seconds, 2.4% of a full preflight's 4,759, so no cut of it moves the preflight much.
- The summed test time here, 110.7 s, is the module alone; the profile's 214 s came from the whole package segment,
  where the module's tests share the machine with every other module's.

### AC1, AC3 and AC4

- AC1 is not met: Story 117.26 already derives each job once per run, and the one-derivation variant, which met the
  probe, failed AC4.
- AC3 does not apply; the story stops at the measurement.
- AC4 is not met by the dispatched variant (the live segment's wall grew 16%), and with no code landing there is
  nothing left to judge against it. Every run is in the table above.

## Criteria from v6 epics.md (Story 117.52)

As the operator whose PR waits on steward's two suite halves,
I want the trigger-map derivation computed once per run, and each prove-row scenario's git history built once per run,
So that the two modules that hold most of steward's test time stop repeating the same work in every worker and every test.

**Type:** chore • **Effort:** M • **Deps:** 98.1, 157.1, 157.2 • **FR/AD:** spec-pyforge-steward STEWRD-CAP-175 / FR-49 (realized, no text change); no AD moves
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py` (the derivation read once per run), `src/shared/packages/pyforge-steward/tests/unit/test_preflight_prove_row.py` (each scenario's history built once and copied), `src/shared/packages/pyforge-steward/tests/conftest.py`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/test-architecture.md` (regenerated)
**Spec:** `planning-artifacts/specs/spec-117-52-steward-s-two-slowest-test-modules-make-what-they-share-once-per-run.md`
**Given** profiles alone on `52e5953e03`: `pyforge-steward-test` 40 s and 386 CPU-seconds, 62% of its summed test time in `test_preflight_prove_row.py` (120 tests, each building a git history and running pytest in a subprocess); `pyforge-steward-live-test` 64 s and 676 CPU-seconds, 28% in `test_station_tests_trigger_map.py`, whose `real_derivation()` takes about 10 s and is computed again in each xdist worker that runs one of the module's tests
**When** the derivation is computed once per run, under a lock in a directory that lives one run, and read by every worker; and the prove-row module's cost is first split between building histories and the node subprocesses `prove_row.run_node` starts, then the larger part is cut (a history built once and copied per test as a directory, or fewer node subprocesses where a test does not judge them)
**Then** the trigger-map module computes the derivation once in a run on eight workers, the prove-row module's summed test time falls by at least a quarter (or its spec records why not and the story stops at the measurement), and each half's median of three runs takes less CPU than the profile and a wall within 10% of it
**And** no assertion is removed or weakened, no test is skipped or re-marked, a test that writes into its history works on its own copy, and the coverage reports and floors are the same
**Status:** done

## Covers (v7 ids)

Added 2026-12-19 by steward Story 166.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `STEWRD-REQ-48` (FR-49). Restored on the evidence of `archive-v6/epics.md` line 8668, the archived Story 117.52's `**FR/AD:**` field: spec-pyforge-steward CAP-175 / FR-49 (realized, no text change); no AD moves

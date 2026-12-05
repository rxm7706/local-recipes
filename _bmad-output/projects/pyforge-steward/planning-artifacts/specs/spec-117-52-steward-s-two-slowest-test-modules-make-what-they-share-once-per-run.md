---
title: "117.52: Steward's two slowest test modules make what they share once per run"
type: 'chore'
created: '2026-12-05'
status: 'backlog'
story: 117-52-steward-s-two-slowest-test-modules-make-what-they-share-once-per-run
spec: spec-pyforge-steward
difficulty: 'medium'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
surface:
  - 'src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py'
  - 'src/shared/packages/pyforge-steward/tests/unit/test_preflight_prove_row.py'
  - 'src/shared/packages/pyforge-steward/tests/conftest.py'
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
- The trigger-map derivation is computed once per run. Either the module's tests share one xdist group, so one worker
  computes it, or the first worker writes the result, keyed by a digest of the files it reads, to a directory the
  run's workers share, and the others read it. The story chooses by measuring both.
- Each prove-row scenario's git history is built once per run, as a template, and copied (`git clone --local` or a
  directory copy) for each test that uses it; a test that writes into its history works on its own copy.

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
**Then** the derivation is computed once in the run and each scenario's history is built once
**And** every test passes with the same assertions

- **AC1: one derivation per run.** A run of the live half on eight workers computes `real_derivation()` once,
  counted by a probe, and the module's summed test time falls below the profile's 184 s.
- **AC2: one history per scenario.** Each prove-row scenario's history is built once per run; the module's summed
  test time falls below the profile's 214 s.
- **AC3: a writing test is isolated.** A test that commits into its history leaves the template and every other
  test's copy unchanged.
- **AC4: the saving is measured.** Both halves, run alone on eight workers as in the profile, take less CPU than 386
  and 676 CPU-seconds, and this spec records the CPU and wall each takes.

## Verification

- `pixi run --frozen -e pyforge-steward pytest src/shared/packages/pyforge-steward/tests/unit/test_preflight_prove_row.py src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py -q`

</intent-contract>

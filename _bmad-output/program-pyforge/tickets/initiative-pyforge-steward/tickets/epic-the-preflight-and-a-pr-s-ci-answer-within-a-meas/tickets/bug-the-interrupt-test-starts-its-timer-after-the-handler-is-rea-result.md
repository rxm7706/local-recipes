---
title: "the interrupt test starts its timer after the handler is ready"
ticket: 61
status: built
interactive: false
review: none
baseline_revision: "b1120abb14dbbd451e3f28a8b2701a0bdaaa10b1"
---

# 117.61 result

## Verification & AC Proof

The entry covers `STEWRD-CAP-175`. Runs below are of 2026-12-31 on branch `w4-117-61`, judged against `b1120abb14dbbd451e3f28a8b2701a0bdaaa10b1`. Independent review is a later session. Full `pr-preflight` was not run. The ticket was not edited.

`T` is `src/shared/packages/pyforge-steward/tests/unit/test_preflight_scratch.py`. Production `run_preflight` still installs `_on_sigint` at `src/shared/packages/pyforge-steward/src/pyforge/steward/preflight.py:2479` before any lane starts; the race was in the test.

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| BUG-01 timer | `T:298` to `:313`: the timer starts from `run_ctx`, after a lane is running, and only when `signal.getsignal(SIGINT)` is `_on_sigint` | `pixi run --frozen -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/unit/test_preflight_scratch.py::test_sigint_keeps_scratch_root -q --tb=short` | exit 0; 1 passed in 0.95s |
| BUG-02 scratch | `T:329` to `:331`: interrupt still asserts `EXIT_INTERRUPT`, the scratch root is a directory, and stderr names the kept logs | same named test, and `pixi run --frozen -e pyforge-steward pyforge-steward-live-test` | named test exit 0; live suite exit 0: 2718 passed, 4 skipped, then 75 passed |
| BUG-03 no-change | judged on the baseline test: `threading.Timer(0.3, interrupt)` started before `preflight.run_preflight` | eight runs of the named test on `b1120abb1` at load 17.12 to 20.37 | BUG-03 does not hold: 8 of 8 exited 2 with `KeyboardInterrupt` and `no tests ran`. A quiet pass is not this proof |

**Red first.** On the baseline order, an assertion that the SIGINT handler is `_on_sigint` before `timer.start()` failed: exit 1, handler `default_int_handler`. After the timer moved into `run_ctx`, the same named test exited 0. A scratch copy that starts the timer before `run_preflight` and keeps that assertion exited 1 with the same `default_int_handler` failure.

**Under load after the fix.** Eight runs of the named test, with 16 busy processes, load 11.93 to 15.72: 8 of 8 exited 0.

**Suites.** `pixi run --frozen -e pyforge-steward pyforge-steward-test` exit 0: 3318 passed, 4 skipped, then 33 passed. `pixi run --frozen -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py -q` exit 0: 72 passed. `T` as a module: 11 passed, exit 0.

**Not proven here.** Independent review, a full `pr-preflight`, and a push.

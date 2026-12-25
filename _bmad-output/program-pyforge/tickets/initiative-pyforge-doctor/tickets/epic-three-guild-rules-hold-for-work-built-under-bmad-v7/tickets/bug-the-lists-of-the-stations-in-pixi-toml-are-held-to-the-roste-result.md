---
title: "the lists of the stations in pixi.toml are held to the roster"
ticket: 7
status: done
---

## Verification & AC Proof

`T` is `src/shared/packages/pyforge-doctor/tests/meta/test_no_unheld_copy_of_a_roster_list.py`. `RUN` is
`.pixi/envs/pyforge-doctor/bin/python -m pytest T -q -p no:cacheprovider`. No code changed but the test, so the red runs edit
`pixi.toml` and the roster, not a fix; `scripts/worktree_sweep.py` changed in its docstring alone. The lead wrote this bug.

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
|----|----------------------------|-------------------------|-----------------|
| V1 each of the five lists is compared both ways | `T:553`, `T:578`, `T:589` | `RUN` | exit 0, `94 passed` |
| V2 red on a leg taken out of `pyforge-station-tests` | `T:589` | `RUN -k pixi_list_of_the` with `pyforge-warden-live-test` taken out of `pixi.toml` | exit 1, `1 failed`: `lacks pyforge-warden-live-test@pyforge-warden` |
| V2 red on a leg taken out of `pyforge-station-coverage-gates` | `T:589` | the same with `pyforge-warden-coverage-gate` taken out | exit 1, `1 failed`: `lacks pyforge-warden-coverage-gate@pyforge-warden` |
| V3 red on a roster with a station more, and with one less | `T:594` | `RUN`, five cases, one for each list | exit 0 |

| Gate | Exit | Output |
|------|------|--------|
| `test_station_tests_trigger_map.py` (steward) | 0 | `72 passed` |
| `ruff`, `ruff-format`, `mypy` | 0 | |
| `tests/scripts/test_worktree_sweep.py` | 0 | `141 passed` |

### Not run or not verified

- Neither whole suite of doctor was run for this bug before the review.
- The comparison is by name: that a leg's task exists and runs the station's suite is not checked here.
- An override of the task for one platform, and `args` added to a leg, leave the test green; `pixi.toml` holds neither today.

## Review

2026-12-24, one independent review at `233cabfc`: `FAIL (wording)`, the code and the test found sound (a leg removed, repeated, given another
environment or written as a string turns the test red, 24 legs each; a parse of `pixi.toml` found no sixth list). The record said that no test
compared the coverage-gate list, which steward's `test_preflight_selection.py` holds, and that a scan would read some of the lists, where it reads
none. The lead then corrected those texts and the sentence on `INSPECT` in the docstring of `scripts/worktree_sweep.py` and in
`docs/how-to/manage-worktrees-with-bmad.md`, which the closure check of Epic 89 had found false.

Verdict: closed by the lead on 2026-12-24 under the operator's rule for a review that fails on wording alone (the steward Dream's entry "How the
rest of the v7.3.0 effort is built"). The reviewer did not read these last changes.

---
title: "the lists of the stations in pixi.toml are held to the roster"
ticket: 7
status: in-review
---

## Verification & AC Proof

`T` is `src/shared/packages/pyforge-doctor/tests/meta/test_no_unheld_copy_of_a_roster_list.py`. `RUN` is
`.pixi/envs/pyforge-doctor/bin/python -m pytest T -q -p no:cacheprovider`. No line of a shipped program changed, so the red runs edit
`pixi.toml` and the roster, not a fix. The lead wrote this bug.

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

The docstring of `scripts/worktree_sweep.py` and `docs/how-to/manage-worktrees-with-bmad.md` said that the worktrees of a station whose
tree cannot be read go to `INSPECT`; only the unmerged ones do. Both sentences are corrected in the same commit (the closure check of Epic 89).

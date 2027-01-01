---
title: "preflight reruns only the lanes that were not green"
ticket: 1
status: in-review
interactive: false
review: none
baseline_revision: "9d469d589e00bc9eed296dbe00c2eb03f58c2a50"
---

# 248.1 result

Independent review is a later session. Full `pr-preflight` was not run.

## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| STEWRD-CAP-218 rerun | `src/shared/packages/pyforge-steward/src/pyforge/steward/preflight.py:685` `cached_ok_lanes`; `:2371` skips green lanes of the last non-ok run of this state | `pixi run --frozen -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/unit/test_preflight_lane_cache.py::test_a_red_run_repeated_on_an_unchanged_tree_reruns_only_lanes_that_were_not_green` | red exit 1 before the fix; green exit 0 after |
| STEWRD-CAP-218 changed | `preflight.py:685-748` requires the same clean `TreeState` | `.../test_preflight_lane_cache.py::test_a_tree_that_changed_since_the_red_run_runs_every_selected_lane` | exit 0 |
| STEWRD-CAP-218 off | `preflight.py:834` `lane_cache_enabled`; `:2371` | `.../test_preflight_lane_cache.py::test_the_flag_off_runs_every_selected_lane` | exit 0 |
| plant red and green | `preflight.py:2575-2579` never starts a cached green lane | `.../test_preflight_lane_cache.py::test_a_planted_red_lane_and_a_green_lane_repeat_on_the_same_tree` | red exit 1 before the fix; green exit 0 after |
| red lane never skipped | `preflight.py:735-736` skips a lane only when its last status is `ok` | `.../test_preflight_lane_cache.py::test_a_red_lane_is_never_skipped` | exit 0 |
| Story 117.17 whole-run reuse | `preflight.py:633` `reusable_run` unchanged in its green-run rule | `.../test_preflight_verdict_reuse.py` and `test_whole_run_green_reuse_still_starts_no_lane` | exit 0 (70 passed with the new files) |
| two-state flag | `src/shared/packages/pyforge-steward/tests/unit/test_lane_cache_flag.py` names `pyforge.steward.lane_cache` with `flag_states` | `pixi run --frozen -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/unit/test_lane_cache_flag.py` | red exit 2 before the names existed; green exit 0 after |
| flag tree | `src/platform/config/flags.json:2118`; overlays `flag-overlays.json:142`, `:284`, `:426` | core `test_flags.py`; `platform-ci-local -- --test` | exit 0; exit 0 |
| station suites | steward package and live-tree halves | `pixi run --frozen -e pyforge-steward pyforge-steward-test` then `pyforge-steward-live-test` | exit 0 (3326 passed, 4 skipped); exit 0 (2719 passed, 4 skipped) |
| trigger map | `tests/meta/test_station_tests_trigger_map.py` | `pixi run --frozen -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py -q` | exit 0 (72 passed) |
| tickets.py | blob `e9a7f0325a97c1d3b21ebd71df13723ce07db685` | `git hash-object _bmad/method/scripts/tickets.py` | unchanged |
| revert-fix proof | `preflight.py:2371` cache gate | the two new rerun tests with that gate disabled, then restored | red exit 1 with the fix off; green exit 0 after restore |
| docs re-verify | `docs/how-to/run-and-read-pr-preflight.md`; `bootstrap-a-machine-with-steward.md`; `docs/tutorials/onboard-a-machine.md`; `docs/how-to/set-up-macos-windows-or-linux.md` | `pixi run -e pyforge-guild detectors-ci` | first run exit 1 (stale pages); after second hop exit 0 |
| Surface reconcile | per-story bookkeeping under steward, doctor and marshal | `pixi run -e pyforge-guild spec-surface-check`; scoped stamps | check exit 0; each stamp exit 0 and wrote nothing WHILE `pyforge.doctor.narrowed_docs_checks` is on |

Ruling: lane cache applies only when `reuse` is true, the same opt-in as Story 117.17 whole-run reuse. Cost if wrong: `PYFORGE_PREFLIGHT_REUSE=0` would still skip green lanes after a red run.

Ruling: a cached green lane is journaled as `ok` with `cached: true`, so a later green whole-run reuse can cover every selected lane. Cost if wrong: the next run would rerun every lane after a successful partial rerun.

Ruling: lane cache uses the same half-hour window as Story 117.17. Cost if wrong: a red rerun after 30 minutes would skip lanes the ticket still allows, or would rerun more than the ticket requires.

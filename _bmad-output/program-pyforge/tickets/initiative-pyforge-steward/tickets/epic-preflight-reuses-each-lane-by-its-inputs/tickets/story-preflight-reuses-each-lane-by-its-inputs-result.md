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

Send-back after independent review 1 returned NOT CLEAR (review tree
`5fff1d6e5056acef9c3e3b4167d3abed9edb591c`). This session fixed F1, F3, F4, F5, F6 and F7, re-verified docs
(F8), and left F2 for the operator (see `## Follow-ups`). All paths below are under
`src/shared/packages/pyforge-steward/src/pyforge/steward/` unless noted.

## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| STEWRD-CAP-218 rerun | `preflight.py:743` `cached_ok_lanes`; `:2449` gate; `:2653` consumes the cached results | `pytest .../test_preflight_lane_cache.py::test_a_red_run_repeated_on_an_unchanged_tree_reruns_only_lanes_that_were_not_green` | exit 0 |
| STEWRD-CAP-218 changed | `preflight.py:784` refuses a source whose tree is not this run's | `.../test_preflight_lane_cache.py::test_a_tree_that_changed_since_the_red_run_runs_every_selected_lane` | exit 0 |
| STEWRD-CAP-218 off | `preflight.py:907` `lane_cache_enabled`; `:2449` gate | `.../test_preflight_lane_cache.py::test_the_flag_off_runs_every_selected_lane` | exit 0 |
| F1 newest judged source | `preflight.py:784` the cache source is the newest judged run, refused on another/null tree | `.../test_preflight_lane_cache.py::test_a_tree_that_changed_and_came_back_reruns_every_lane[commit_then_reset, dirty_edit_then_checkout]`; `::test_a_later_run_with_a_null_tree_reruns_every_lane` | red before the fix (false green / skipped red lane); green exit 0 after |
| F3 lane-cache age | `preflight.py:664` `_lane_executed_seconds_ago`, `:643` `_run_finished_at`, used `:804`; cached row carries `executed_at`/`cached_from` `:807-816` | `.../test_preflight_lane_cache.py::test_cached_ok_lanes_reruns_a_lane_whose_execution_is_older_than_the_window` | red before; green after; scratch mutation of `:804` fails it |
| F3 reuse age | `preflight.py:683` `reusable_run`, per-lane age `:735-739` | `.../test_preflight_lane_cache.py::test_reusable_run_rejects_a_green_run_whose_cached_lane_is_stale` | red before; green after; scratch mutation of `:738` fails it |
| F4 receipt | `preflight.py:794` `preflight-prove-rows` is never lane-cached | `.../test_preflight_lane_cache.py::test_a_partial_rerun_keeps_a_readable_preflight_receipt` | red before; green after; scratch mutation of `:794` fails it |
| F5 flag fallback | `preflight.py:907` `lane_cache_enabled` reads `default=False` | `.../test_lane_cache_flag.py::test_lane_cache_falls_back_to_off_on_an_unreadable_or_incomplete_tree[malformed, no_tree_in_reach, missing_key]` | red before (read True); green after (False) |
| F6 medians | `preflight.py:336` `lane_medians` and `:373` `lane_work_medians` skip `cached: true` rows | `.../test_preflight_lane_cache.py::test_cached_rows_do_not_poison_lane_medians` | red before; green after; scratch mutation of `:336` fails it |
| F7 red lane never skipped | `preflight.py:797` skips a lane only when its own last status is `ok`; `:797`/`:655` rows only count `ok` | `.../test_preflight_lane_cache.py::test_a_red_lane_is_never_skipped` (≥3 lanes); `::test_a_red_lane_with_a_green_stand_in_is_not_skipped`; `::test_a_lane_that_was_not_green_is_not_counted_green_for_a_stand_in[cancelled, not-run]` | exit 0; scratch mutations of `:797` (own guard) and `:655` (`_ok_lane_rows`) each fail them |
| F7 stand-in / all-skip / reuse gate | stand-in fallback `:801`; all-skip guard `:818`; reuse gate `:2449` | `.../test_preflight_lane_cache.py::test_a_cached_stand_in_lane_is_skipped`; `::test_a_non_ok_run_with_all_selected_lanes_green_is_not_a_whole_run_reuse`; `::test_reuse_disabled_runs_every_selected_lane` | exit 0; scratch mutations of each line fail the matching test |
| Story 117.17 whole-run reuse | `preflight.py:683` `reusable_run` green-run rule unchanged except the F3 per-lane age | `.../test_preflight_verdict_reuse.py` and `test_whole_run_green_reuse_still_starts_no_lane` | exit 0 |
| two-state flag | `.../tests/unit/test_lane_cache_flag.py` names `pyforge.steward.lane_cache` with `flag_states` | `pytest .../test_lane_cache_flag.py` | exit 0 |
| gates: three unit files | `.../test_preflight_lane_cache.py`, `test_lane_cache_flag.py`, `test_preflight_verdict_reuse.py` | `pytest <the three files> -q` | exit 0 (86 passed) |
| station suites | steward package and live-tree halves | `pyforge-steward-test` then `pyforge-steward-live-test` | exit 0 (3342 passed, 4 skipped); exit 0 (2719 passed, 4 skipped) |
| trigger map | `tests/meta/test_station_tests_trigger_map.py` | `pytest .../test_station_tests_trigger_map.py -q` | exit 0 (72 passed) |
| core flags | `src/shared/packages/pyforge-core/tests/unit/test_flags.py` | `pytest .../pyforge-core/.../test_flags.py -q` | exit 0 (4 passed) |
| lint-types | ruff, ruff-format, mypy, version & pre-commit checks | `pixi run -e pyforge-guild lint-types` | exit 0 |
| detectors-ci | repo detectors incl. `spec-surface`, `docs-currency` | `pixi run -e pyforge-guild detectors-ci` | exit 0 (warns only; no fail) |
| spec-surface-check | steward surface governs the changed files; no steward drift | `pixi run -e pyforge-guild spec-surface-check` | exit 0 (`no drift`; warns are pre-existing atlas/marshal/scribe) |
| tickets.py | blob `e9a7f0325a97c1d3b21ebd71df13723ce07db685` | `git hash-object _bmad/method/scripts/tickets.py` | unchanged |
| docs (F8) | `docs/how-to/run-and-read-pr-preflight.md:122` states the 30-minute window, `PYFORGE_PREFLIGHT_REUSE=0` turning the cache off, and the full-selection rerun | `pixi run -e pyforge-guild detectors-ci` (`docs-currency`) | exit 0 |

Ruling: lane cache applies only when `reuse` is true, the same opt-in as Story 117.17 whole-run reuse. Cost if wrong: `PYFORGE_PREFLIGHT_REUSE=0` would still skip green lanes after a red run.

Ruling (F1): only the newest judged run (a run or `reuse` record, never an `install` record) may be the cache source; a later judged run on another tree or a null tree makes every selected lane run. Cost if wrong: a stale artifact from a run on another tree fools a skipped consumer (false green), or a red lane under a null tree is skipped.

Ruling (F3): a cached lane carries `executed_at`, the finish time of the run that really ran it, propagated across a chain of partial reruns; the half-hour window is measured from it for both the lane cache and `reusable_run`. Cost if wrong: a chain of partial reruns keeps a lane green forever.

Ruling (F4): `preflight-prove-rows` is never lane-cached, so its receipt report always lives under the run that executed it (the brief's sanctioned "or that lane is never cached"). Cost if wrong: a partial rerun loses the preflight receipt.

## Follow-ups

- A rerunning red lane can read stale outputs of a green producer lane the lane cache skipped. In `src/shared/packages/pyforge-steward/src/pyforge/steward/preflight.py:743` `cached_ok_lanes` skips a producer whose last run was green, so a consumer it reruns (`pages-check` reads `pages-build`'s `docs-site/build/site`; the eight coverage gates in `scripts/coverage_gates_ci.py:672` read `.steward/coverage/*.json` their suites wrote) reads a file no lane in this run regenerated, and the F1 fix does not close it because a task run outside the preflight can rewrite those files with no journal record. The ticket says rerun only the lanes that were not green, so also running every green producer a rerunning lane depends on departs from that literal text and is the operator's ruling (independent review recommended option (a): run the producers). Severity: high

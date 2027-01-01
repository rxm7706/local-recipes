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
`5fff1d6e5056acef9c3e3b4167d3abed9edb591c`). That send-back fixed F1, F3, F4, F5, F6 and F7, re-verified docs
(F8), and left F2 for the operator (see `## Follow-ups`). Send-back 2, after re-review 1 returned NOT CLEAR,
closed G1 (a run killed after its `ok` install record, before its run record, no longer lets the lane cache skip
a lane — false green / skipped red lane), added the G2 chain-propagation write-path test, corrected the G3 docs
(the how-to, `contract.md` and `contract/STEWRD-CAP-218.md`: `preflight-prove-rows` always reruns and when an
all-green selection does or does not skip), and recast the G4 result-file citations to the post-G1 tree.

F2 is now closed. The operator selected (2027-01-01) option B: a new permanent flag
`pyforge.steward.lane_cache_producers`, shipped off, whose on path reruns each green selected producer a not-green
selected lane depends on, walking the preflight lane graph's depends-on edges (producers of producers included); off,
the default, a green producer is skipped like any other green lane, so the default retry keeps the ticket's speed.
`DW-steward-248-1` is closed by the landed flag (resolution cites path:line in the deferred-work ledger). All paths
below are under `src/shared/packages/pyforge-steward/src/pyforge/steward/` unless noted.

Send-back 4, after the independent re-review of `3fb08dfef` returned NOT CLEAR, closed that re-review's three
findings, each a test or docs change only — no production lane-cache line moved, so every implementation citation
below is unchanged from `3fb08dfef`:
- **re-review F1** (the three lane-cache tests asserted an exact `runs.started` order, but `run_preflight` runs lanes
  on `jobs=2` threads so independent lanes may start in either order): the three assertions now compare per-run lane
  *sets*, never an interleaving (`test_preflight_lane_cache.py`, the three tests below). 45 repeats of the three
  tests fail 0 times, and a skip-breaking mutant still reds one of them.
- **re-review F2** (the how-to said the whole selection runs again "when every selected lane was green in that red
  run"): `docs/how-to/run-and-read-pr-preflight.md:122` now says "when every selected lane was green and none must
  rerun" and that when a selected lane must rerun the green lanes beside it are skipped, matching `contract.md:217`;
  the producer-refresh sentences are kept. The docs-site copy is the same inode, so the one edit carries to both.
- **re-review F3** (the G1 `ok`-install rule ignored a red install only by the `verdict == "ok"` gate at
  `preflight.py:812`, with no test fixing that behaviour): a new test now proves a later red install never
  invalidates the lane cache, red on a scratch revert of `:812` and green on HEAD.

## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| STEWRD-CAP-218 rerun | `preflight.py:749` `cached_ok_lanes`; `:2521` gate; `:2729-2733` consumes the cached results | `pytest .../test_preflight_lane_cache.py::test_a_red_run_repeated_on_an_unchanged_tree_reruns_only_lanes_that_were_not_green` | exit 0 |
| STEWRD-CAP-218 changed | `preflight.py:800` refuses a source whose tree is not this run's | `.../test_preflight_lane_cache.py::test_a_tree_that_changed_since_the_red_run_runs_every_selected_lane` | exit 0 |
| STEWRD-CAP-218 off | `preflight.py:966` `lane_cache_enabled`; `:2521` gate | `.../test_preflight_lane_cache.py::test_the_flag_off_runs_every_selected_lane` | exit 0 |
| re-review F1 order-insensitive | test-only: the three AC tests compare per-run lane *sets* because the test helper `_run` passes `jobs=2` (`test_preflight_lane_cache.py:83`), so `run_preflight` runs the two lanes on two threads and each appends from its own thread; no production change | the three tests repeated 45× (`f1_evidence.py`, `f1-*` logs) | fail count 0 over 45 runs; a skip-breaking mutant (cached results not consumed, `:2729`) still reds `test_a_red_run_repeated_on_an_unchanged_tree_reruns_only_lanes_that_were_not_green` (exit 1) |
| STEWRD-CAP-218 producers off | `preflight.py:979` `lane_cache_producers_enabled` reads `default=False`; the producer-refresh branch `:850` runs only WHILE it is on, so a green producer is skipped like any other green lane | `.../test_lane_cache_producers_flag.py::test_producers_off_skips_a_green_producer_of_a_not_green_selected_lane`; `::test_run_preflight_skips_the_green_producer_when_the_flag_is_off`; `::test_lane_cache_producers_flag_states`; `::test_producers_flag_falls_back_to_off_on_an_unreadable_or_incomplete_tree[malformed, no_tree_in_reach, missing_key]` | exit 0 |
| STEWRD-CAP-218 producers on | `preflight.py:857` `_drop_reran_producers` drops each green selected producer a rerunning selected lane depends on, walking the depends-on edges (producers of producers included; an unselected producer stays out); wired at `:2530` `rerun_producers=lane_cache_producers_enabled()` and applied at `:850` | `.../test_lane_cache_producers_flag.py::test_producers_on_reruns_a_green_producer_of_a_not_green_selected_lane`; `::test_producers_on_reruns_producers_of_producers`; `::test_producers_on_leaves_an_unselected_producer_out_of_the_run`; end-to-end `::test_run_preflight_reruns_the_green_producer_when_the_flag_is_on` | red before the fix (the green producer is skipped; proven by the `run_preflight` node with the fix reverted); green exit 0 (11 passed) after |
| F1 newest judged source | `preflight.py:800` the cache source is the newest judged run, refused on another/null tree | `.../test_preflight_lane_cache.py::test_a_tree_that_changed_and_came_back_reruns_every_lane[commit_then_reset, dirty_edit_then_checkout]`; `::test_a_later_run_with_a_null_tree_reruns_every_lane` | red before the fix (false green / skipped red lane); green exit 0 after |
| F3 lane-cache age | `preflight.py:669` `_lane_executed_seconds_ago`, `:648` `_run_finished_at`, used `:834`; cached row carries `executed_at`/`cached_from` `:837-839` | `.../test_preflight_lane_cache.py::test_cached_ok_lanes_reruns_a_lane_whose_execution_is_older_than_the_window` | red before; green after; scratch mutation of `:834` fails it |
| F3 reuse age | `preflight.py:688` `reusable_run`, per-lane age `:743` | `.../test_preflight_lane_cache.py::test_reusable_run_rejects_a_green_run_whose_cached_lane_is_stale` | red before; green after; scratch mutation of `:743` fails it |
| F4 receipt | `preflight.py:825` `preflight-prove-rows` is never lane-cached | `.../test_preflight_lane_cache.py::test_a_partial_rerun_keeps_a_readable_preflight_receipt` | red before; green after; scratch mutation of `:825` fails it |
| F5 flag fallback | `preflight.py:966` `lane_cache_enabled` reads `default=False` | `.../test_lane_cache_flag.py::test_lane_cache_falls_back_to_off_on_an_unreadable_or_incomplete_tree[malformed, no_tree_in_reach, missing_key]` | red before (read True); green after (False) |
| F6 medians | `preflight.py:316` `lane_medians` and `:350` `lane_work_medians` skip `cached: true` rows | `.../test_preflight_lane_cache.py::test_cached_rows_do_not_poison_lane_medians` | red before; green after; scratch mutation of `:316` fails it |
| F7 red lane never skipped | `preflight.py:828` skips a lane only when its own last status is `ok`; `:828`/`:660` rows only count `ok` | `.../test_preflight_lane_cache.py::test_a_red_lane_is_never_skipped` (≥3 lanes); `::test_a_red_lane_with_a_green_stand_in_is_not_skipped`; `::test_a_lane_that_was_not_green_is_not_counted_green_for_a_stand_in[cancelled, not-run]` | exit 0; scratch mutations of `:828` (own guard) and `:660` (`_ok_lane_rows`) each fail them |
| F7 stand-in / all-skip / reuse gate | stand-in fallback `:831`; all-skip guard `:848`; reuse gate `:2521` | `.../test_preflight_lane_cache.py::test_a_cached_stand_in_lane_is_skipped`; `::test_a_non_ok_run_with_all_selected_lanes_green_is_not_a_whole_run_reuse`; `::test_reuse_disabled_runs_every_selected_lane` | exit 0; scratch mutations of each line fail the matching test |
| G1 killed-run cache invalidation | `preflight.py:802-815` a dangling `ok` install (`phase: install`) newer than the cache source whose `run_id` has no run record makes every selected lane run | `.../test_preflight_lane_cache.py::test_a_dangling_ok_install_after_the_red_run_reruns_every_lane`; `::test_a_lane_gone_red_in_a_killed_reuse_off_run_is_not_skipped`; `::test_an_ok_install_older_than_the_cache_source_does_not_block_reuse` | red before the fix (false green / skipped red lane); green exit 0 after |
| G1 red install ignored (re-review F3) | `preflight.py:812` the `and record.get("verdict") == "ok"` gate: a red install started no lane, so it never invalidates the cache source; the older red run's green lane is still skipped | `.../test_preflight_lane_cache.py::test_a_red_install_after_the_red_run_does_not_block_reuse` | green exit 0 on HEAD; red (exit 1) when `:812` is reverted on a scratch copy (`f3copy`, `f3-red-verdict-ok-reverted.log`) — no production change on this branch |
| G2 chain propagation (write path) | `preflight.py:837` `cached_from` and `:838` `executed_at` carry the run that executed a lane across partial reruns | `.../test_preflight_lane_cache.py::test_a_chain_of_partial_reruns_propagates_the_run_that_executed_a_lane` | exit 0; scratch mutation of `:838` (clock refresh) and of `:837` (`cached_from`) each fail it |
| Story 117.17 whole-run reuse | `preflight.py:688` `reusable_run` green-run rule unchanged except the F3 per-lane age | `.../test_preflight_verdict_reuse.py` and `test_whole_run_green_reuse_still_starts_no_lane` | exit 0 |
| two-state flag (lane_cache) | `.../tests/unit/test_lane_cache_flag.py` names `pyforge.steward.lane_cache` with `flag_states` | `pytest .../test_lane_cache_flag.py` | exit 0 |
| two-state flag (producers) | `.../tests/unit/test_lane_cache_producers_flag.py` names `pyforge.steward.lane_cache_producers` with `flag_states` | `pytest .../test_lane_cache_producers_flag.py -q` | exit 0 (11 passed) |
| gates: unit files | `.../test_preflight_lane_cache.py`, `test_lane_cache_flag.py`, `test_lane_cache_producers_flag.py`, `test_preflight_verdict_reuse.py` | `pytest <the four files> -q` | exit 0 (102 passed; send-back 4 re-run, +1 new G1 red-install test) |
| station suites | steward package and live-tree halves | `pyforge-steward-test` then `pyforge-steward-live-test` | exit 0 (3358 passed, 4 skipped); exit 0 (2719 passed, 4 skipped) |
| trigger map | `tests/meta/test_station_tests_trigger_map.py` | `pytest .../test_station_tests_trigger_map.py -q` | exit 0 (72 passed) |
| core flags | `src/shared/packages/pyforge-core/tests/unit/test_flags.py` (`_FLAG_GATE_KEYS` carries `pyforge.steward.lane_cache_producers`) | `pytest .../pyforge-core/.../test_flags.py -q` | exit 0 (4 passed) |
| lint-types | ruff, ruff-format, mypy, version & pre-commit checks | `pixi run -e pyforge-guild lint-types` | exit 0 |
| detectors-ci | repo detectors incl. `spec-surface`, `docs-currency` | `pixi run -e pyforge-guild detectors-ci` | exit 0 (warns only; no fail) |
| spec-surface-check | steward surface governs the changed files; no steward drift | `pixi run -e pyforge-guild spec-surface-check` | exit 0 (`no drift`; warns are pre-existing atlas/marshal/scribe) |
| tickets.py | blob `e9a7f0325a97c1d3b21ebd71df13723ce07db685` | `git hash-object _bmad/method/scripts/tickets.py` | unchanged |
| docs (F8) | `docs/how-to/run-and-read-pr-preflight.md:122` states the 30-minute window, `PYFORGE_PREFLIGHT_REUSE=0` turning the cache off, and the full-selection rerun | `pixi run -e pyforge-guild detectors-ci` (`docs-currency`) | exit 0 |
| docs all-green wording (re-review F2) | `docs/how-to/run-and-read-pr-preflight.md:122` now says the whole selection runs again "when every selected lane was green and none must rerun" and that a selected lane that must rerun skips the green lanes beside it, matching `contract.md:217`; producer-refresh sentences kept; docs-site copy is the same inode | `pixi run -e pyforge-guild detectors-ci` (`docs-currency`) | exit 0 |

Ruling: lane cache applies only when `reuse` is true, the same opt-in as Story 117.17 whole-run reuse. Cost if wrong: `PYFORGE_PREFLIGHT_REUSE=0` would still skip green lanes after a red run.

Ruling (F1): only the newest judged run (a run or `reuse` record, never an `install` record) may be the cache source; a later judged run on another tree or a null tree makes every selected lane run. Cost if wrong: a stale artifact from a run on another tree fools a skipped consumer (false green), or a red lane under a null tree is skipped.

Ruling (F3): a cached lane carries `executed_at`, the finish time of the run that really ran it, propagated across a chain of partial reruns; the half-hour window is measured from it for both the lane cache and `reusable_run`. Cost if wrong: a chain of partial reruns keeps a lane green forever.

Ruling (F4): `preflight-prove-rows` is never lane-cached, so its receipt report always lives under the run that executed it (the brief's sanctioned "or that lane is never cached"). Cost if wrong: a partial rerun loses the preflight receipt.

Ruling (G1): the cache source stays the newest judged run, and an `ok` install record newer than it whose `run_id` has no run record (one carrying `lanes`) forces every selected lane to run — the signal of a run that started its lanes and died before journaling a verdict (SIGTERM/SIGHUP/SIGKILL leave no record; only SIGINT journals `interrupted`). A red install (the failed-install `verdict: red` record) started no lane and is ignored; an install older than the cache source is moot, because the later red run re-established this tree's verdict. Running more lanes stays inside the ticket, so this is not an operator decision. Cost if wrong: a killed run's tree change or red lane is invisible and the next run skips a lane it must run (false green / skipped red lane). The Story 117.17 whole-run green-reuse rule has the same blind spot for a killed `REUSE=0` red run after a green run (`:719` skips records without `lanes`); it is pre-existing, not this Story's, and `reusable_run`'s green-run walk is not G1's judged-run walk, so it is left open and named in the hand-back.

Ruling (F2, operator 2027-01-01): the operator selected option B — a new permanent flag `pyforge.steward.lane_cache_producers`, shipped off. WHILE it is off (the default), a green producer is skipped like any other green lane, so the default retry keeps the ticket's speed. WHILE it is on (with `pyforge.steward.lane_cache` on), a rerunning not-green selected lane also reruns each green *selected* producer it depends on — `_drop_reran_producers` (`preflight.py:857`) walks the preflight lane graph's depends-on edges, pulling a producer of a producer that itself reruns back in too, and leaving a producer this run did not select out. This closes `DW-steward-248-1`: on the on path a consumer never reads a skipped producer's stale output. The `flag.default` mapping stays `on` in the ticket because `pyforge.steward.lane_cache` ships on; both keys are the permanent class, so the flag gate does not compare that mapping to the tree. Cost if wrong (off kept as default): the F2 staleness stays reachable only when the operator turns the flag on and relies on it, which is the opt-in the operator asked for.

The Story 117.17 whole-run green-reuse blind spot (a `PYFORGE_PREFLIGHT_REUSE=0` red run killed after a green run on the same tree: `reusable_run` at `preflight.py:719` skips journal records with no `lanes`, so the killed run does not take the green verdict back) is pre-existing and not this Story's; closing it is not required to land this flag, so it stays open and is named in the hand-back. It is deliberately not written as a `## Follow-ups` item, because this brief mints no new deferred-work id.

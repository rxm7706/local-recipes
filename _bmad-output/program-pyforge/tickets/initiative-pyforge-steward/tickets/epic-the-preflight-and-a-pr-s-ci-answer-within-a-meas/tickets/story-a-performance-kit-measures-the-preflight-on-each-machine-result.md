---
title: "a performance kit measures the preflight on each machine"
ticket: 59
status: built
interactive: false
review: none
baseline_revision: "2683cc62ae0cd6ade961c1765427d8aae4fe89ee"
---

# 117.59 result

## Verification & AC Proof

The entry covers `STEWRD-CAP-175`. Runs below are of 2026-12-31 on branch `parallel-perf-kit`. Independent review is a later session. Full `pr-preflight` was not run.

`kit/` stands for `evals/parallel-perf/kit/`. Every test is in `tests/scripts/test_parallel_perf_kit.py`. The file exits 0 in `pyforge-guild` and in `pyforge-ci`, the CI environment.

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| STEWRD-CAP-175 refuse | `kit/compare.py:21` to `:24` | `tests/scripts/test_parallel_perf_kit.py::test_case_1_compare_refuses_when_machine_and_commits_both_differ`, `::test_case_1_compare_shows_one_difference_at_a_time` | exit 0; refused for another CPU and for another power mode, with nothing on stdout; one difference alone prints the table |
| STEWRD-CAP-175 private | `kit/collect.py:36` to `:44`, `:65` to `:71`; `kit/machine.py:1` | `::test_case_2_results_hold_no_home_path_user_or_host_name`, `::test_case_2_tracked_files_hold_no_home_path` | exit 0; the raw journal holds all three, the three result files hold none |
| STEWRD-CAP-175 frozen | `kit/inputs.toml` | `::test_case_3_every_frozen_commit_is_a_full_hash` | exit 0; nine commits of 40 characters |
| STEWRD-CAP-175 quiet | `kit/lib.sh:12`; called at `kit/run.sh:7`, `kit/setup.sh:3`, `kit/to-main.sh:3`, `kit/all.sh:5` | `::test_case_4_a_busy_machine_starts_nothing` | exit 0; the scripts exit 3 for each of five busy processes and start nothing |
| STEWRD-CAP-175 dead run | `kit/run.sh:35`, `:37`; `kit/collect.py:12` to `:18`, `:51` | `::test_case_5_a_dead_run_gives_no_result`, `::test_case_5_an_interrupted_run_stops_its_units` | exit 0; `run.sh` exits 5 and no journal row is kept, neither the older one nor that of the run beside the dead one |
| STEWRD-CAP-175 fit | `kit/lib.sh:20`; `kit/all.sh:14` to `:18` | `::test_case_6_only_the_runs_that_fit_in_memory_count`, `::test_case_6_one_run_that_fits_is_not_repeated`, `::test_case_8_the_whole_measurement_mixes_nothing` | exit 0; two runs under `touched-four-only2` and `full-parallel-jobs2-only2`; with room for one, both parallel runs are skipped and the output says so |
| STEWRD-CAP-175 one fits | `kit/all.sh:16`; `kit/collect.py:77` to `:79` | `::test_case_6_one_run_that_fits_is_not_repeated`, `::test_case_6_a_dead_solo_run_is_why_four_were_skipped` | exit 0; no parallel run starts, and the summary says why |
| STEWRD-CAP-175 platform | `kit/lib.sh:3`; `kit/run.sh:32` to `:34` | `::test_case_7_macos_stops_with_the_message`, `::test_case_5_a_kernel_without_peak_memory_stops_the_measurement` | exit 0; the scripts exit 4 with the message and create nothing; a kernel without `memory.peak` stops the measurement after one run |
| STEWRD-CAP-175 separate | `kit/all.sh:7`, `:9`; `kit/collect.py:57`; `kit/lib.sh:9`, one raw folder for each label | `::test_case_8_the_whole_measurement_mixes_nothing` | exit 0; a second run exits 2 and leaves `runs.json` byte for byte, and raw files of an older attempt and of another label are not counted |
| STEWRD-CAP-175 flag states | `scripts/parallel_perf_switch.py:19`, asked at `kit/lib.sh:6`; `src/platform/config/flags.json:2028` | `tests/scripts/test_parallel_perf_kit.py::test_case_9_the_flag_stops_the_kit_when_off`, `::test_case_9_a_copy_outside_a_checkout_runs`, `::test_case_9_the_flag_is_registered_and_on` | exit 0, on and off; off exits 6 before a clone; no flag file, or a copy outside a checkout, runs |
| STEWRD-CAP-175 record | `kit/collect.py:43`, `:65` to `:71` | attended: `kit/setup.sh`, then `kit/run.sh touched-89-r1 touched default d` on the Framework 16 in `power-saver` mode, then `kit/collect.py all` | exit 0 for each; one row for PR 89: 161 s wall, 1,272 CPU-s, 6.6 GB peak, 14 lanes, none red |

Verify line of the Story: `python3 evals/parallel-perf/kit/compare.py` on the tracked Framework 16 folder against itself prints 1.00 in every row and exits 0.

**Red first.** Against the scripts as they came, 25 of the first 30 tests failed. The other five check what the scripts already did, and each turned red when that check was broken in a scratch copy. So did the 31st test and the switch's move to `scripts/`.

**The trial is a first run in a new clone.** That is why it is slower than the 106 s median of the tracked results. The first measurement's own warm-up of this pull request took 220 s and 1,343 CPU-s. The trial's row is not tracked, and its clones are removed.

**Not proven here.** `kit/all.sh` has run from end to end only with stand-ins for the preflight, pixi and systemd. No parallel run and no full run was made with the kit's scripts as they are now.

Ruling: the switch is read under `scripts/`, not in the kit, because the flag gate counts readers under `src/` and `scripts/` only. Cost if wrong: one more file to remove with the flag.

Ruling: each run may use an equal share of the free memory, in place of the fixed 24, 14 and 13 GB caps. Cost if wrong: a cap that is too small for a run on a small machine ends that run, and the summary names it.

Ruling: an experiment in which one run died has no result at all. Cost if wrong: a good run beside a dead one is thrown away and must be measured again.

## Review

Independent review on 2026-12-31, in a session that did not build this: PASS on `7f6bb4769`, with no blocking finding. Its six points to fix, and the attribution of three choices in the Story's Notes, are in the commit after that one:

- The report's start times for quick lanes and its text on decision D are recomputed from `runs.json`. Its top 3 sum follows the ranges in its own table.
- The README says to edit `kit/inputs.toml`, because the scripts read no other file.
- A kernel without `memory.peak` ends the measurement after the first run.
- The summary names a parallel step that was skipped.
- Two tests keep a margin when the free memory changes while they run.

The reviewer confirmed that commit, `4c108ea3b`: PASS. CI then showed that the flag key was missing from steward's public contract, which the next commit adds. That commit also stops a run that was killed for memory from being taken for an old kernel.

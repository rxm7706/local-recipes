---
title: "every remaining gate reads its switch from main"
ticket: 1
status: built
baseline_revision: "0f8ea0784775639ea30ab4ed13e9b9b0c53312e3"
---

# 245.1 result

## Verification & AC Proof

The entry covers `STEWRD-CAP-222`. Runs below are of 2027-01-02 on branch `w4-245-1-sb1` after send-back 2. Independent review of this send-back is a later session. Full `pr-preflight` was not run.

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| STEWRD-CAP-222 registry | `scripts/gate_flags.toml:37` | `src/shared/packages/pyforge-steward/tests/meta/test_remaining_gate_switches.py::test_each_remaining_live_gate_has_one_well_formed_key` | exit 0 |
| STEWRD-CAP-222 keys | `src/platform/config/flags.json:2163` | `src/shared/packages/pyforge-steward/tests/meta/test_remaining_gate_switches.py::test_the_named_keys_are_present_in_the_flag_tree` | exit 0 |
| STEWRD-CAP-222 overlays | `src/platform/config/flag-overlays.json:138` | `src/shared/packages/pyforge-steward/tests/meta/test_remaining_gate_switches.py::test_each_environment_overlay_holds_detectors_sweep_and_pre_push` | exit 0 |
| STEWRD-CAP-222 binary | `src/shared/packages/pyforge-core/src/pyforge/core/gate_flags.py:74` | `src/shared/packages/pyforge-core/tests/unit/test_gate_flags.py::test_a_gate_switch_with_another_value_fails_validation` | exit 0 |
| STEWRD-CAP-222 trigger | `src/shared/packages/pyforge-core/src/pyforge/core/gate_flags.py:12`; `src/shared/packages/pyforge-core/src/pyforge/core/gate_flags.py:74` | `src/shared/packages/pyforge-core/tests/unit/test_gate_flags.py::test_the_reader_does_not_treat_schedule_as_a_switch_value` | exit 0 |
| STEWRD-CAP-222 main | `src/shared/packages/pyforge-core/src/pyforge/core/gate_flags.py:127`; `.github/workflows/lint-types.yml:112`; `.github/workflows/pyforge-station-tests.yml:820` | `src/shared/packages/pyforge-core/tests/unit/test_gate_flags.py::test_a_live_shallow_pr_checkout_without_base_sha_reads_the_parent`; `src/shared/packages/pyforge-steward/tests/meta/test_remaining_gate_switches.py::test_the_core_and_testing_kit_job_checkouts_keep_the_base_parent` | exit 0 |
| STEWRD-CAP-222 base | `src/shared/packages/pyforge-core/src/pyforge/core/gate_flags.py:207`; `src/shared/packages/pyforge-core/src/pyforge/core/gate_flags.py:218`; `.github/workflows/lint-types.yml:112`; `.github/workflows/pyforge-station-tests.yml:820`; `.github/workflows/pyforge-station-tests.yml:842`; `.github/workflows/pyforge-station-tests.yml:873`; `.github/workflows/pyforge-station-tests.yml:894` | `src/shared/packages/pyforge-core/tests/unit/test_gate_flags.py::test_a_live_shallow_pr_checkout_without_base_sha_reads_the_parent`; `src/shared/packages/pyforge-steward/tests/meta/test_remaining_gate_switches.py::test_the_lint_types_job_checkout_keeps_the_base_parent`; `src/shared/packages/pyforge-steward/tests/meta/test_remaining_gate_switches.py::test_the_core_and_testing_kit_job_checkouts_keep_the_base_parent` | exit 0 |
| STEWRD-CAP-222 skip | `src/shared/packages/pyforge-core/src/pyforge/core/gate_flags.py:151`; `scripts/flag_gate_check.py:1496`; `src/shared/packages/pyforge-steward/src/pyforge/steward/preflight.py:2258`; `src/shared/packages/pyforge-marshal/src/pyforge/marshal/dispatch_verify.py:839`; `src/shared/packages/pyforge-steward/tests/conftest.py:150`; `src/shared/packages/pyforge-core/tests/conftest.py:15`; `src/shared/packages/pyforge-testing-kit/tests/conftest.py:22`; `scripts/nic_config_secret_scan.py:91`; `.github/workflows/pyforge-station-tests.yml:2141`; `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/__main__.py:352`; `tests/scripts/conftest.py:31`; `scripts/coverage_gates_ci.py:625`; `.agents/hooks/pre-shell.py:3958`; `.agents/hooks/pre-shell.py:4020` | `src/shared/packages/pyforge-steward/tests/unit/test_remaining_gate_surfaces.py::test_main_off_skips_records_and_exits_zero_on_every_surface`; `tests/scripts/test_nic_config_secret_scan.py::test_system_python_skips_the_scan_when_secret_scans_is_off_on_origin_main`; `src/shared/packages/pyforge-steward/tests/meta/test_summary_checks_workflows.py::test_the_live_station_tests_summary_step_skips_when_the_switch_is_off`; `src/shared/packages/pyforge-doctor/tests/unit/test_sources_ledger_regression_gate.py::test_the_ledger_regression_cli_skips_when_the_switch_is_off`; `tests/scripts/test_scripts_conftest_station_suites.py::test_scripts_conftest_skips_the_session_when_station_suites_is_off`; `tests/scripts/test_coverage_gates_ci_driver.py::test_the_coverage_driver_skips_when_station_suites_is_off`; `tests/scripts/test_pre_shell_hook.py::test_245_1_session_denials_off_on_origin_main_skips_the_hook`; `tests/scripts/test_pre_shell_hook.py::test_245_1_session_denials_on_on_origin_main_still_denies`; `tests/scripts/test_pre_shell_hook.py::test_245_1_session_denials_fail_open_when_origin_main_is_missing`; depth-2 clone skip of `station_suites` | exit 0 |
| STEWRD-CAP-222 list | `src/shared/packages/pyforge-core/src/pyforge/core/gate_flags.py:86` | `src/shared/packages/pyforge-core/tests/unit/test_gate_flags.py::test_a_run_that_skipped_two_gates_lists_both` | exit 0 |
| STEWRD-CAP-222 branch | `src/shared/packages/pyforge-core/src/pyforge/core/gate_flags.py:207` | `src/shared/packages/pyforge-core/tests/unit/test_gate_flags.py::test_a_branch_that_turns_a_gate_off_while_main_has_it_on_reads_on` | exit 0 |
| STEWRD-CAP-222 parked | `src/platform/config/flags.json:2178`; `src/shared/packages/pyforge-core/src/pyforge/core/gate_flags.py:195` | `src/shared/packages/pyforge-steward/tests/meta/test_remaining_gate_switches.py::test_the_five_parked_loop_checks_stay_in_the_tree_with_switches_off` | exit 0 |
| STEWRD-CAP-222 pause | `.github/workflows/lint-types.yml:53` | `src/shared/packages/pyforge-steward/tests/meta/test_remaining_gate_switches.py::test_pause_variables_still_pause_the_matching_workflow_job` | exit 0 |
| STEWRD-CAP-222 flag states | `src/platform/config/flags.json:2163`; `src/shared/packages/pyforge-core/src/pyforge/core/gate_flags.py:106` | `src/shared/packages/pyforge-steward/tests/unit/test_gate_flags_flag.py` | exit 0, on and off |

Ruling: the shared origin/main reader lives in `pyforge.core.gate_flags`, because stations cannot import `pyforge.doctor`. Cost if wrong: doctor and core readers could drift; missing or unreadable still reads on.

Ruling: a fixture that sets `PYFORGE_FLAGS_PATH` keeps that tree's switch, reached through `ENV_FLAGS_PATH` so core keeps one tree resolver. Cost if wrong: a fixture that forgets the env var reads origin/main.

Ruling: a parked-loop check's own pytest fixture still runs the check while its switch is off, because CFE skill tests cannot be edited. Cost if wrong: a parked check stays on during pytest even after main turns it off.

Ruling: each station suite's pytest `conftest.py`, `tests/scripts/conftest.py`, `scripts/coverage_gates_ci.py`, and the coverage stub on each suite job consult `station_suites`. Cost if wrong: an off switch would skip pytest and leave detectors scripts or a missing coverage upload still running.

Send-back 2: `core-test`, `core-live-test`, `testing-kit-test` and `testing-kit-live-test` now check out at `fetch-depth: 2` (`.github/workflows/pyforge-station-tests.yml:820`, `:842`, `:873`, `:894`). A depth-2 clone of the send-back HEAD, PR env, no `GITHUB_BASE_SHA`, no `origin/main`, read `source_ref` as `HEAD^1`. A scratch fixture whose parent held `station_suites` composed off and whose child `flags.json` was on skipped with `skipped station_suites: switch off` and returned 0. `guild-container` still uses a default checkout (`:2056`) and does not run on `pull_request` (`:2048`). Team-memory record `.agents/memory/feedback/roster-row-session-guard-write-forbids-editing-agents-hooks.md:11` now names roster id `session-guard-write`.

## Follow-ups

- Three initiative tickets stay behind their memlog and still red pyforge-scribe-live-test. marshal CORE-CAP-17 decision 88c0b59a4dd66409 and steward STEWRD-CAP-218 decision 64828458d8c5c328 and event bfc5cc5b50397748 are unchanged versus origin/main; `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md` and `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md` need the lead's bmad-agent-po follow. Severity: high



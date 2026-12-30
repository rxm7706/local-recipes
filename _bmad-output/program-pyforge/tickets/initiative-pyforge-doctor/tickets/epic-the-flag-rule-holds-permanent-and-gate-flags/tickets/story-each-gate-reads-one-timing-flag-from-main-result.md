---
title: "each gate reads one on-or-off switch from main"
ticket: 4
status: built
baseline_revision: "6c670e3a2f37ff5f7d310e2f57711427061e1149"
---

## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| DOCTOR-CAP-124 registry | `scripts/gate_flags.toml:6`; `src/shared/packages/pyforge-doctor/tests/meta/test_gate_flag_registry.py:52` | `pixi run -e pyforge-doctor python -m pytest src/shared/packages/pyforge-doctor/tests/meta/test_gate_flag_registry.py::test_each_registry_row_names_one_well_formed_key -q` | pass |
| DOCTOR-CAP-124 guild | `scripts/gate_flags.toml:8`; `src/shared/packages/pyforge-doctor/tests/meta/test_gate_flag_registry.py:63` | `src/shared/packages/pyforge-doctor/tests/meta/test_gate_flag_registry.py::test_the_flag_gate_row_uses_a_guild_gate_key` | pass; key `pyforge.guild.gate.flag_gate` |
| DOCTOR-CAP-124 binary | `src/shared/packages/pyforge-doctor/src/pyforge/doctor/gate_flag_reader.py:58` (`validate_switch`) | `src/shared/packages/pyforge-doctor/tests/unit/test_gate_flag_reader.py::test_a_gate_switch_with_another_value_fails_validation` | pass; `pr` and `schedule` raise |
| DOCTOR-CAP-124 main | `src/shared/packages/pyforge-doctor/src/pyforge/doctor/gate_flag_reader.py:85` (`read_gate`); `:132` (`ORIGIN_MAIN`) | `src/shared/packages/pyforge-doctor/tests/unit/test_gate_flag_reader.py::test_a_branch_that_turns_a_gate_off_while_main_has_it_on_reads_on` | pass; mutation to `HEAD` failed the same test (exit 1) |
| DOCTOR-CAP-124 base | `src/shared/packages/pyforge-doctor/src/pyforge/doctor/gate_flag_reader.py:121` (`source_ref` uses `GITHUB_BASE_SHA` on `pull_request`) | `src/shared/packages/pyforge-doctor/tests/unit/test_gate_flag_reader.py::test_a_ci_pull_request_checkout_reads_the_base_commit` | pass |
| DOCTOR-CAP-124 missing | `src/shared/packages/pyforge-doctor/src/pyforge/doctor/gate_flag_reader.py:98` | `src/shared/packages/pyforge-doctor/tests/unit/test_gate_flag_reader.py::test_a_missing_key_reads_on`; `src/shared/packages/pyforge-doctor/tests/unit/test_gate_flag_reader.py::test_an_unreadable_tree_reads_on` | pass |
| DOCTOR-CAP-124 skip | `src/shared/packages/pyforge-doctor/src/pyforge/doctor/gate_flag_reader.py:112` (`apply_gate`) | `src/shared/packages/pyforge-doctor/tests/unit/test_gate_flag_reader.py::test_a_gate_whose_switch_is_off_records_a_skip_and_exits_0` | pass |
| DOCTOR-CAP-124 protected | `scripts/gate_flags.toml` (`protected = true`); `src/shared/packages/pyforge-doctor/tests/meta/test_gate_flag_registry.py:70` | `src/shared/packages/pyforge-doctor/tests/meta/test_gate_flag_registry.py::test_each_protected_gate_is_marked` | pass |
| DOCTOR-CAP-124 trigger | `src/shared/packages/pyforge-doctor/src/pyforge/doctor/gate_flag_reader.py:121` (schedule is not a source ref or a switch value) | `src/shared/packages/pyforge-doctor/tests/unit/test_gate_flag_reader.py::test_a_schedule_trigger_is_not_a_flag_value` | pass |
| DOCTOR-CAP-124 flag states | `src/shared/packages/pyforge-doctor/src/pyforge/doctor/gate_flag_reader.py:53` | `src/shared/packages/pyforge-doctor/tests/unit/test_gate_flag_reader_flag.py` | 2 passed |
| Notes | Fixture `force_gate_on` (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/gate_flag_reader.py:76`); reader flag off runs every gate (`:89`) | `src/shared/packages/pyforge-doctor/tests/unit/test_gate_flag_reader.py::test_a_fixture_forces_a_gate_on_even_when_main_has_it_off`; `src/shared/packages/pyforge-doctor/tests/unit/test_gate_flag_reader.py::test_when_the_reader_flag_is_off_every_gate_runs_as_before` | pass |
| Notes | `pyforge.doctor.gate_flag_reader` and gate keys in `src/platform/config/flags.json`; no `_SHIPPED_CLOCKS` / `_SHIPPED_BOOLEANS` rows | `pixi run -e pyforge-guild flag-gate-check` | exit 0, 2986 specs judged |

## Review

Build session; independent review is a later session.

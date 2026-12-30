---
title: "a story declares several flags and no new exemption"
ticket: 2
status: built
interactive: false
review: medium
baseline_revision: "aefb32e756acb4d51bf758e451b6fe3a418d37d8"
---

## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| DOCTOR-CAP-124 several | `scripts/flag_rule.py:338` (`flag_keys` accepts a string or a list) | `pixi run -e pyforge-guild python -m pytest tests/scripts/test_flag_rule.py::test_a_story_with_two_keys_is_flag -q` | pass |
| DOCTOR-CAP-124 each | `scripts/flag_gate_check.py:877` (landed spec judged per key) | `tests/scripts/test_flag_gate_check.py::test_a_landed_story_whose_second_key_is_missing_from_the_tree_names_that_key` | pass; finding names the second key |
| DOCTOR-CAP-124 retired | `scripts/flag_gate_check.py:1281` (`flag-exempt-retired`) | `tests/scripts/test_flag_gate_check.py::test_a_new_story_with_a_retired_exemption_fails` | 4 passed |
| DOCTOR-CAP-124 kept | `docs/governance/flag-rule-baseline.json` `retired_exemption_stories` (789 paths) | `tests/scripts/test_flag_gate_check.py::test_an_existing_story_with_a_retired_exemption_passes`; live `flag-gate-check` | 4 passed; live gate exit 0, 2986 specs, 0 fail |
| DOCTOR-CAP-124 mandate | `_bmad/custom/bmad-agent-po.toml:14` | `tests/scripts/test_po_asks_for_a_gate_flag.py` | pass; rendered PO skill contains `gate flag` |
| DOCTOR-CAP-124 dispatch | `scripts/flag_gate_check.py --spec` consulted by marshal dispatch | `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch.py::test_dispatch_refuses_a_story_whose_second_flag_key_is_invalid` | pass |
| DOCTOR-CAP-124 flag states | `src/shared/packages/pyforge-doctor/src/pyforge/doctor/multi_key_flags.py` | `pixi run -e pyforge-doctor python -m pytest src/shared/packages/pyforge-doctor/tests/unit/test_multi_key_flags_flag.py -q` | 2 passed |
| Notes | 789 judged Stories carried a retired exemption before and after | live count vs `retired_exemption_stories` | 789 = 789 |
| Notes | `pyforge.doctor.multi_key_flags` registered in `src/platform/config/flags.json`; shipped-flag tables `_SHIPPED_CLOCKS`, `per_environment` and `_SHIPPED_BOOLEANS` carry it | `pixi run -e pyforge-core python -m pytest src/shared/packages/pyforge-core/tests/unit/test_flags.py::test_every_flag_in_the_shipped_tree_carries_the_five_string_fields src/shared/packages/pyforge-core/tests/unit/test_flags.py::test_the_shipped_tree_records_each_flags_owner_story_and_dates src/shared/packages/pyforge-core/tests/unit/test_flags.py::test_the_shipped_tree_reads_the_same_values_in_every_environment_as_before_the_metadata -q`; `pixi run -e platform-ci-test python -m pytest src/platform/tests/test_openfeature_file_flags.py::test_the_shipped_tree_with_metadata_evaluates_as_it_did_without src/platform/tests/test_openfeature_file_flags.py::test_every_flag_in_the_shipped_tree_carries_its_metadata_through_the_file_provider -q` | pass |

Ruling: retired exemption values and grandfathered Story paths live on `docs/governance/flag-rule-baseline.json`, because `docs/governance/guild-roster.json` is operator-owned and the session hook refused the edit. Cost if wrong: the roster and the baseline can drift until an operator copies the four values onto the roster.

## Review

Executed `medium` as an inline two-pass over the diff: `flag_keys` accepts a list, the gate judges each key, retired exemptions fail unless the Story path is on the stamped grandfather list, and the switch OFF keeps one key. Independent reviewer subagents were not launched: this session is a nested subagent and starts no further session. No confirmed defect stayed open.

- Verdict: PASS

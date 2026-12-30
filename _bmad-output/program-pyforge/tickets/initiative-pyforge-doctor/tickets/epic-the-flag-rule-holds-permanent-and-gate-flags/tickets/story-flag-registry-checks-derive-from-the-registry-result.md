---
title: "flag registry checks derive from the registry"
ticket: 3
status: built
baseline_revision: "aefb32e756acb4d51bf758e451b6fe3a418d37d8"
---

## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| DOCTOR-CAP-124 clocks | `src/shared/packages/pyforge-core/tests/unit/test_flags.py:63` (`check_metadata` over the registry); `src/shared/packages/pyforge-core/tests/meta/test_derived_flag_clocks.py:14` | `pixi run -e pyforge-core pytest src/shared/packages/pyforge-core/tests/meta/test_derived_flag_clocks.py src/shared/packages/pyforge-core/tests/unit/test_flags.py -q` | pass; `_SHIPPED_CLOCKS` absent |
| DOCTOR-CAP-124 booleans | `src/platform/tests/test_openfeature_file_flags.py:1147` | `pixi run --frozen -e platform-ci-test env -u PYTHONSAFEPATH python -m pytest src/platform/tests/test_openfeature_file_flags.py::test_the_platform_flag_tests_have_no_hand_kept_boolean_table -q` | pass |
| DOCTOR-CAP-124 new | `src/shared/packages/pyforge-core/tests/unit/test_derived_flag_checks.py:44`; `src/platform/tests/test_openfeature_file_flags.py:1166` | core and platform fixture tests with one extra valid flag | pass |
| DOCTOR-CAP-124 bad | `src/shared/packages/pyforge-core/tests/unit/test_derived_flag_checks.py:48`; `src/platform/tests/test_openfeature_file_flags.py:1186` | malformed fixture names `pyforge.doctor.fixture_bad` | pass |
| DOCTOR-CAP-124 flag states | `src/shared/packages/pyforge-doctor/src/pyforge/doctor/derived_flag_checks.py:7` | `pixi run -e pyforge-doctor pytest src/shared/packages/pyforge-doctor/tests/unit/test_derived_flag_checks_flag.py -q` | 2 passed |
| Notes | Marshal heal unions JSON registries only (`dispatch_landing.py:103`); `_FLAG_GATE_KEYS` keeps landed stories' Verification files naming each key | `pixi run -e pyforge-guild flag-gate-check` | exit 0, 2986 specs judged |

## Review

Build session; independent review is a later session.

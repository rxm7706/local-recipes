---
title: "a permanent flag has no cleanup clock"
ticket: 1
status: built
interactive: false
review: medium
baseline_revision: "67c0dd4708d73afd74585d67a7a94fb82cd11053"
---

## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| DOCTOR-CAP-124 class | `scripts/flag_rule.py` (`is_permanent_tree_flag`, `METADATA_CLEANUP_PERMANENT`); `src/shared/packages/pyforge-core/src/pyforge/core/flags.py` (`check_metadata` permanent branch) | `pixi run -e pyforge-guild python -m pytest src/shared/packages/pyforge-core/tests/unit/test_flags_reader.py::test_a_permanent_cleanup_by_skips_the_ninety_day_arithmetic -q` | pass |
| DOCTOR-CAP-124 clock | `scripts/flag_gate_check.py` (`judge_tree_metadata` skips clock when permanent) | `pixi run -e pyforge-guild python -m pytest tests/scripts/test_flag_gate_check.py -k permanent -q` | 4 passed |
| DOCTOR-CAP-124 mismatch | `scripts/flag_gate_check.py` (`judge_spec_env_defaults` skips permanent) | same `-k permanent` run | no `flag-default-env-mismatch` in permanent mismatch test |
| DOCTOR-CAP-124 clock kept | `scripts/flag_gate_check.py` (ordinary flags unchanged) | `tests/scripts/test_flag_gate_check.py::test_an_overdue_ordinary_flag_still_gets_flag_clock_overdue_with_the_switch_on` | pass |
| DOCTOR-CAP-124 block | `scripts/flag_rule.py` (`is_permanent_story_cleanup`) | `tests/scripts/test_flag_rule.py::test_a_story_block_with_permanent_cleanup_is_flag` | pass |
| DOCTOR-CAP-124 flag states | `src/shared/packages/pyforge-doctor/src/pyforge/doctor/permanent_flags.py` | `pixi run -e pyforge-doctor python -m pytest src/shared/packages/pyforge-doctor/tests/unit/test_permanent_flags_flag.py -q` | 2 passed |
| Notes | `pyforge.doctor.permanent_flags` registered in `src/platform/config/flags.json` | `pixi run -e pyforge-guild flag-gate-check` | exit 0, 2978 specs judged |
| S-13.7 | memlog reconcile lines on doctor, steward, marshal initiatives | `python scripts/spec_surface_reconcile.py` | exit 0 OK |

## Review

Executed `medium` as two inline passes over the diff: permanent-class helpers in `flag_rule.py`, gate skips gated on `permanent_class_enabled`, core metadata accepts `cleanup_by: permanent`, and two-state test uses `flagd_tree` like other stations. No confirmed defects left open.

- Verdict: PASS
---
title: "the pre-push hook honors the local preflight switch"
ticket: 4
status: built
interactive: false
review: none
baseline_revision: "80a0d421d89cdf48d7d8f56d01f8860f61cbdf78"
---

# 241.4 result

## Verification & AC Proof

The entry covers `STEWRD-CAP-218`. Runs below are of 2026-12-31 on branch `steward-241-4`. Independent review is a later session. Full `pr-preflight` was not run.

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| STEWRD-CAP-218 default | `pre_push_gate.py:148`; `scripts/pre_push_preflight.sh:236` | `tests/scripts/test_pre_push_preflight_switch.py::test_an_unset_switch_runs_the_touched_scope` | exit 0 |
| STEWRD-CAP-218 off | `pre_push_gate.py:150`; `scripts/pre_push_preflight.sh:225` | `tests/scripts/test_pre_push_preflight_switch.py::test_off_lets_the_push_through_without_a_preflight` | exit 0 |
| STEWRD-CAP-218 journal | `pre_push_gate.py:151`; hook journals `gate_reason` | `tests/scripts/test_pre_push_preflight_switch.py::test_off_journals_the_opt_out_with_its_reason` | exit 0 |
| STEWRD-CAP-218 full | `pre_push_gate.py:153` | `tests/scripts/test_pre_push_preflight_switch.py::test_full_runs_the_full_scope` | exit 0 |
| STEWRD-CAP-218 alias | `pre_push_gate.py:141`; hook `PYFORGE_PREFLIGHT_SKIP=1` at `:138` | `tests/scripts/test_pre_push_preflight_switch.py::test_skip_alias_acts_as_off` | exit 0 |
| STEWRD-CAP-218 unknown | `pre_push_gate.py:155`; hook refuses at `:210` | `tests/scripts/test_pre_push_preflight_switch.py::test_an_unknown_value_refuses_the_push_and_names_the_three_values` | exit 0 |
| STEWRD-CAP-218 red | `scripts/pre_push_preflight.sh:246` | `tests/scripts/test_pre_push_preflight_switch.py::test_a_red_touched_run_refuses_the_push` | exit 0 |
| STEWRD-CAP-218 flags | `preflight.py` prove-rows skip; touched scope | `src/shared/packages/pyforge-steward/tests/unit/test_pre_push_lane_switch.py::test_a_touched_run_records_a_switched_off_lane_as_skipped` | exit 0 |
| STEWRD-CAP-218 flag states | `pre_push_gate.py:22` `FLAG_KEY`; `src/platform/config/flags.json:2013` | `pixi run --frozen -e pyforge-steward pytest src/shared/packages/pyforge-steward/tests/unit/test_pre_push_flag.py -q -p no:cacheprovider --no-cov` | exit 0, on and off |

Ruling: when `pyforge.steward.gate.pre_push` is on, `PYFORGE_PREFLIGHT` is the hook switch and a lone `PYFORGE_PREFLIGHT_SCOPE` does not override it. Cost if wrong: a pusher who still sets only `PYFORGE_PREFLIGHT_SCOPE=full` gets the touched default.

Ruling: the switch is read from `origin/main` in `pre_push_gate.py`, without importing `pyforge.doctor`. Cost if wrong: the doctor reader and this reader could drift on overlay compose; missing or unreadable still reads on.

## Review

Build session; independent review is a later session.

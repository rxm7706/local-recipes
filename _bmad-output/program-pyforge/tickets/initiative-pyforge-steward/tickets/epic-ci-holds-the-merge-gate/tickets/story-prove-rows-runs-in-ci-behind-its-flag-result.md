---
title: "prove-rows runs in CI behind its flag"
ticket: 2
status: built
interactive: false
review: none
baseline_revision: "b28a22d7b6ba69901f49d53224cd9feb19de6813"
---

# 241.2 result

## Verification & AC Proof

The entry covers `STEWRD-CAP-218`. Runs below are of 2026-12-30 on branch `steward-241-2`. Independent review is a later session.

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| STEWRD-CAP-218 prove | `.github/workflows/detectors.yml` Detectors job step `Prove each fixed deferred-work row` runs `python -m pyforge.steward.prove_rows_gate` | `pixi run --frozen -e pyforge-steward pytest src/shared/packages/pyforge-steward/tests/meta/test_prove_rows_ci_workflow.py -q -p no:cacheprovider --no-cov` | exit 0 |
| STEWRD-CAP-218 whole | `src/shared/packages/pyforge-steward/src/pyforge/steward/prove_rows_gate.py` `prove_fixed_rows` calls `prove_rows(..., per_hunk=False)`; `pixi.toml` lane cmd is `pyforge steward preflight prove-rows` | `src/shared/packages/pyforge-steward/tests/unit/test_prove_rows_gate.py::test_a_fix_spread_over_several_hunks_of_one_file_is_reverted_as_one_proof` | exit 0 |
| STEWRD-CAP-218 fail | `prove_rows_gate.run_ci_step` returns the prove-rows exit when a row is not proved | `src/shared/packages/pyforge-steward/tests/unit/test_prove_rows_gate.py::test_a_fixed_row_whose_test_passes_without_its_fix_fails_the_ci_step` | exit 0; the case builds a vacuous named test and runs `prove_fixed_rows` |
| STEWRD-CAP-218 none | `prove_rows` exits 0 when the branch resolves no fixed row; the CI step uses that exit | `src/shared/packages/pyforge-steward/tests/unit/test_prove_rows_gate.py::test_a_branch_with_no_resolved_row_passes_the_ci_step` | exit 0; the case runs `prove_fixed_rows` on a branch with open rows only |
| STEWRD-CAP-218 local | `pixi.toml` `pr-preflight-lanes` still depends on `preflight-prove-rows` | `src/shared/packages/pyforge-steward/tests/meta/test_prove_rows_ci_workflow.py::test_full_preflight_keeps_the_prove_rows_lane` | exit 0 |
| STEWRD-CAP-218 flag | `prove_rows_gate.skip_preflight_lane`; `preflight.py` skips the lane; `preflight_verify.py` `_prove_rows` records the skip | `src/shared/packages/pyforge-steward/tests/unit/test_prove_rows_flag.py`; `src/shared/packages/pyforge-steward/tests/unit/test_preflight.py::test_the_prove_rows_lane_skips_and_records_when_its_switch_is_off` | exit 0; both read `origin/main` through `enabled` |
| STEWRD-CAP-218 receipt | `preflight_receipt.py` `_prove_rows_counts` returns `(0, 0)` when the lane journal carries a skip | `src/shared/packages/pyforge-steward/tests/unit/test_preflight_receipt.py::test_receipt_after_run_records_when_prove_rows_is_skipped_by_its_switch` | exit 0 |
| STEWRD-CAP-218 flag states | `prove_rows_gate.py` `FLAG_KEY`; `src/platform/config/flags.json` registers the key, default on | `pixi run --frozen -e pyforge-steward pytest src/shared/packages/pyforge-steward/tests/unit/test_prove_rows_flag.py -q -p no:cacheprovider --no-cov` | exit 0, on and off; the real reader reads the tmp repo's `origin/main` switch |

Station suites after the review fix: `pyforge-steward-test` exit 0 (`3215 passed, 4 skipped`); `pyforge-steward-live-test` exit 0 (`2666 passed, 4 skipped` then `75 passed`). `prove_rows_gate.py` unit coverage is 97.7% (`percent_covered` in `.steward/coverage/steward-unit.json`). Full `pr-preflight` was not run, by the review-fix brief. Detectors `timeout-minutes: 25` stays: the Story does not require a raise.

Ruling: the prove-rows switch is read from `origin/main` (the pull request's base in CI) in `prove_rows_gate.py`, without importing `pyforge.doctor` — steward's environment does not carry doctor. Cost if wrong: the doctor reader and this reader could drift on overlay compose; missing or unreadable still reads on.

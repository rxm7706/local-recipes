---
title: "CI enforcement replaces the preflight receipt step"
ticket: 3
status: built
interactive: false
review: none
baseline_revision: "5be6f5a10ad050806f9f590e24cea76e3ffada19"
---

# 241.3 result

## Verification & AC Proof

The entry covers `STEWRD-CAP-218`. Runs below are of 2026-12-31 on branch `steward-241-3`. Independent review is a later session. Full `pr-preflight` was not run.

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| STEWRD-CAP-218 sweep | `.github/workflows/detectors.yml` step `Run repo-scope detectors` runs `python -m pyforge.steward.detectors_sweep_gate`; a non-zero sweep fails the job | `src/shared/packages/pyforge-steward/tests/unit/test_detectors_sweep_gate.py::test_a_planted_detector_failure_fails_the_sweep_step`; `src/shared/packages/pyforge-steward/tests/meta/test_ci_enforcement_replaces_receipt.py::test_the_repo_scope_sweep_step_lets_its_exit_code_stand` | exit 0 |
| STEWRD-CAP-218 receipt | receipt step removed from `.github/workflows/detectors.yml` | `src/shared/packages/pyforge-steward/tests/meta/test_ci_enforcement_replaces_receipt.py::test_the_detectors_job_passes_a_pull_request_with_no_receipt`; `src/shared/packages/pyforge-steward/tests/meta/test_detectors_receipt_step.py::test_detectors_receipt_step_is_gone` | exit 0 |
| STEWRD-CAP-218 parity | each `pr-preflight-lanes` lane maps to a blocking CI job or step | `src/shared/packages/pyforge-steward/tests/meta/test_ci_enforcement_replaces_receipt.py::test_every_full_preflight_lane_has_a_blocking_ci_counterpart` | exit 0 |
| STEWRD-CAP-218 evidence | `preflight_receipt.on_green_full_run` still posts `pyforge/preflight-full` | `src/shared/packages/pyforge-steward/tests/unit/test_preflight_receipt_still_posts.py::test_a_green_full_run_still_posts_the_preflight_full_status` | exit 0 |
| STEWRD-CAP-218 kept | earlier blocking steps remain | `src/shared/packages/pyforge-steward/tests/meta/test_ci_enforcement_replaces_receipt.py::test_the_detectors_job_keeps_each_earlier_blocking_step_except_the_receipt` | exit 0 |
| STEWRD-CAP-218 skipped | `scripts/detectors.py` `_detector_enabled`; skipped rows listed | `tests/scripts/test_detectors_skipped_switch.py::test_a_detector_whose_switch_is_off_is_listed_as_skipped` | exit 0 |
| STEWRD-CAP-218 sweep flag | `detectors_sweep_gate.skip_sweep`; off records skip and exits 0 | `src/shared/packages/pyforge-steward/tests/unit/test_detectors_sweep_gate.py::test_the_sweep_switch_off_records_the_skip_and_passes` | exit 0 |
| STEWRD-CAP-218 trigger | Detectors workflow `on.pull_request` and `on.push.branches: [main]` | `src/shared/packages/pyforge-steward/tests/meta/test_ci_enforcement_replaces_receipt.py::test_the_detectors_workflow_runs_on_pull_request_and_push_to_main` | exit 0 |
| STEWRD-CAP-218 flag states | `detectors_sweep_gate.py` `FLAG_KEY`; `src/platform/config/flags.json` registers the key, default on | `pixi run --frozen -e pyforge-steward pytest src/shared/packages/pyforge-steward/tests/unit/test_detectors_sweep_flag.py -q -p no:cacheprovider --no-cov` | exit 0, on and off |

Ruling: the sweep switch is read from `origin/main` (the pull request's base in CI) in `detectors_sweep_gate.py`, without importing `pyforge.doctor`. Cost if wrong: the doctor reader and this reader could drift on overlay compose; missing or unreadable still reads on.

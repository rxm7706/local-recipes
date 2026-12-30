---
title: "each path-filtered workflow reports one summary check"
ticket: 1
status: built
interactive: false
review: none
baseline_revision: "aefb32e756acb4d51bf758e451b6fe3a418d37d8"
---

# 241.1 result

## Verification & AC Proof

The entry covers `STEWRD-CAP-218`. Runs below are of 2026-12-30 on branch `steward-241-1`. The live GitHub ruleset is unchanged; the operator applies `docs/governance/rulesets/required-checks.json` after these checks report.

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| STEWRD-CAP-218 summary | `.github/workflows/cfe-regression-net.yml:200`, `pages.yml:402`, `pyforge-pip-install.yml:190`, `pyforge-station-tests.yml:1996`, `marshal-local-recipes-seed-oracle.yml:122`, `platform-ci.yml:2247` each add a summary job; pull_request has no paths | `pixi run --frozen -e pyforge-steward pytest src/shared/packages/pyforge-steward/tests/meta/test_summary_checks_workflows.py -q -p no:cacheprovider --no-cov` | exit 0, `12 passed` |
| STEWRD-CAP-218 untouched | `src/shared/packages/pyforge-steward/src/pyforge/steward/summary_checks.py:37` `judge` treats `skipped` as pass | `pixi run --frozen -e pyforge-steward pytest src/shared/packages/pyforge-steward/tests/unit/test_summary_checks.py -q -p no:cacheprovider --no-cov` | exit 0 |
| STEWRD-CAP-218 no work | suite jobs `needs: changes` and `needs.changes.outputs.run == 'true'` | same workflow meta-test | exit 0, `12 passed` |
| STEWRD-CAP-218 failure | `summary_checks.py:19` fails on `failure` or `cancelled` | `src/shared/packages/pyforge-steward/tests/unit/test_summary_checks.py` | exit 0 |
| STEWRD-CAP-218 ruleset | `docs/governance/rulesets/required-checks.json:33-48` lists the six summary checks beside `detectors` and `lint-types` | `pixi run --frozen -e pyforge-guild pytest tests/scripts/test_protected_refs_ruleset_check.py -q -p no:cacheprovider` | exit 0, `34 passed` |
| STEWRD-CAP-218 selection | `preflight_ci.py:1726-1733` expands `github.sha`; `firing_workflows_for_lane` keeps the scratch dir while it evaluates | `pixi run --frozen -e pyforge-steward pytest src/shared/packages/pyforge-steward/tests/unit/test_preflight_selection.py src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py -q -p no:cacheprovider --no-cov` | exit 0, `192 passed` |
| STEWRD-CAP-218 flag states | `summary_checks.py:17` `FLAG_KEY`; `src/platform/config/flags.json` registers the key, default on | `pixi run --frozen -e pyforge-steward pytest src/shared/packages/pyforge-steward/tests/unit/test_summary_checks_flag.py -q -p no:cacheprovider --no-cov` | exit 0, on and off |

Station suites: `pyforge-steward-test` exit 0 (`3180 passed, 4 skipped`); `pyforge-steward-live-test` exit 0 (`2668 passed, 4 skipped` then `75 passed`). `detectors-ci` exit 0.

Ruling: summary jobs judge `needs.*.result` in bash rather than calling Python — `target-version-check` refuses a workflow `python` before estate Python setup — cost if wrong: the bash judge and `summary_checks.judge` could drift; the unit tests still hold the Python judge.

## Summary check names for the operator ruleset

- `cfe-regression-net-summary`
- `pages-summary`
- `pyforge-pip-install-summary`
- `pyforge-station-tests-summary`
- `marshal-local-recipes-seed-oracle-summary`
- `platform-ci-summary`

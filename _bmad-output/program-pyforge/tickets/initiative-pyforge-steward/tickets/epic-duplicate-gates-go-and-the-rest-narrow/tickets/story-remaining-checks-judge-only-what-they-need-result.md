---
title: "remaining checks judge only what they need"
ticket: 2
status: built
baseline_revision: "b28a22d7b6ba69901f49d53224cd9feb19de6813"
---

# 246.2 result

STEWRD-CAP-223. `pyforge.steward.narrowed_gates` stays ON everywhere. ON, remaining checks judge only what they need (`narrowed_gates.py:23`). OFF, those checks keep their earlier reach.

## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| STEWRD-CAP-223 fan-out | `.github/workflows/pyforge-station-tests.yml:670` | `tests/meta/test_story_246_2_narrowed_checks_meta.py` `test_a_one_station_change_runs_only_that_station_live_tree_jobs` | pass; steward src edit fires `steward_live` only |
| STEWRD-CAP-223 citations | `scripts/ad_citation_check.py:616` | `unit/test_story_246_2_remaining_checks.py` `test_citation_check_fails_on_a_bad_citation_the_branch_adds`; `python scripts/ad_citation_check.py` | pass; planted added citation fails; this branch exit 0 |
| STEWRD-CAP-223 clean | `workspace.py:1927` | `unit/test_story_246_2_remaining_checks.py` empty and dirty cases | pass; both skipped |
| STEWRD-CAP-223 catalogs | `docs/reference/skills-catalog.md:20`; `catalog_versions.py` | `meta/test_story_246_2_narrowed_checks_meta.py` `test_catalog_version_cells_are_derived` | pass |
| STEWRD-CAP-223 budget | `test_preflight_budget_keys.py:73` | `unit/test_story_246_2_remaining_checks.py` `test_a_missing_preflight_budget_row_is_allowed` | pass |
| STEWRD-CAP-223 meta | `test_no_station_assumes_local_recipes.py:38`; `test_atlas_environments_lock.py:37` | `meta/test_story_246_2_narrowed_checks_meta.py` `test_cross_station_meta_tests_take_foreign_inputs_from_fixtures` | pass |
| STEWRD-CAP-223 planted | citation `--added-only`; catalog planted mismatch | unit citation test; meta planted catalog test | pass |
| STEWRD-CAP-223 flag states | `narrowed_gates.py:23` | `unit/test_narrowed_gates_flag.py` | pass |
| steward suites | — | `pixi run -e pyforge-steward pyforge-steward-test`; `pyforge-steward-live-test` | exit 0: 3193 passed, 4 skipped, then 33 passed; live 2668 passed, 4 skipped, then 75 passed |

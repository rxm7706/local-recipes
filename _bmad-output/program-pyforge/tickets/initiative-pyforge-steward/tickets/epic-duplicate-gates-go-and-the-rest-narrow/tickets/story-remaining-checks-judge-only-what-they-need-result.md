---
title: "remaining checks judge only what they need"
ticket: 2
status: built
interactive: false
review: none
baseline_revision: "b28a22d7b6ba69901f49d53224cd9feb19de6813"
---

# 246.2 result

STEWRD-CAP-223. `pyforge.steward.narrowed_gates` stays ON everywhere. ON, remaining checks judge only what they need (`narrowed_gates.py:23`). OFF, those checks keep their earlier reach.

Independent review FAIL on `1bcce4567b` is closed on this build: narrowed citation scan keeps AD and bare CAP, judges added lines, library catalog cells are derived, planted catalog checker reads the exit code, cross-station guards keep a real-tree proof, atlas lock is a committed fixture, and the budget keys check is exercised with the flag on.

## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| STEWRD-CAP-223 fan-out | `.github/workflows/pyforge-station-tests.yml:232` | `src/shared/packages/pyforge-steward/tests/meta/test_story_246_2_narrowed_checks_meta.py` `test_a_one_station_change_runs_only_that_station_live_tree_jobs` | pass; steward src edit fires `steward_live` only |
| STEWRD-CAP-223 citations | `scripts/ad_citation_check.py:606`; `scripts/ad_citation_check.py:676` | meta citation tests for prefixed ids, planted unresolved bare architecture and capability ids, and added-lines vs whole file; `python scripts/ad_citation_check.py` | pass; planted in-scope defects fail; this branch exit 0 |
| STEWRD-CAP-223 clean | `workspace.py:1927` | `src/shared/packages/pyforge-steward/tests/unit/test_story_246_2_remaining_checks.py` empty and dirty cases | pass; both skipped |
| STEWRD-CAP-223 catalogs | `docs/reference/library-llms-full.md`; `catalog_versions.py:73` | `test_catalog_version_cells_are_derived`; `python -m pyforge.steward.catalog_versions` | pass; library cells match derived pixi specs, including a2a-sdk `>=1.4.1` |
| STEWRD-CAP-223 budget | `preflight_budget.py:263`; `src/shared/packages/pyforge-steward/tests/meta/test_preflight_budget_keys.py` | unit keys-check tests with planted missing row, flag on and off | pass; flag on allows the missing row; flag off fails it |
| STEWRD-CAP-223 meta | `src/shared/packages/pyforge-steward/tests/meta/test_no_station_assumes_local_recipes.py:98`; `src/shared/packages/pyforge-steward/tests/meta/test_atlas_environments_lock.py:56`; fixture `pixi.lock` | meta real-tree proof; committed fixture lock; no checkout-lock fallback in `_locked` | pass |
| STEWRD-CAP-223 planted | citation `--added-only`; catalog checker | meta planted citation tests; `test_a_planted_catalog_version_mismatch_fails_the_catalog_checker` | pass; checker exit != 0 on planted `0.0.0-planted` |
| STEWRD-CAP-223 flag states | `narrowed_gates.py:23` | `src/shared/packages/pyforge-steward/tests/unit/test_narrowed_gates_flag.py` | pass |
| steward suites | — | `pixi run -e pyforge-steward pyforge-steward-test`; `pyforge-steward-live-test` | exit 0: 3194 passed, 4 skipped, then 33 passed; live 2684 passed, 4 skipped, then 75 passed |

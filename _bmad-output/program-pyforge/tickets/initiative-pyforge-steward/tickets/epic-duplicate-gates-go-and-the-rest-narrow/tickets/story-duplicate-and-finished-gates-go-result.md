---
title: "duplicate and finished gates go"
ticket: 1
status: built
baseline_revision: "45041437860e5acceffdc44a23aaff646fd696f0"
---

# 246.1 result

STEWRD-CAP-223. `pyforge.steward.narrowed_gates` is ON everywhere (`src/platform/config/flags.json:1698`, overlays `src/platform/config/flag-overlays.json`). ON, `scripts/detectors.py:245` skips `platform_ci_test_requirements_check`, `cap_citation_check` and `older_skill_name_check`. OFF, those detectors still run. `scripts/ad_citation_check.py:500` folds the older-form capability citation check. The eight BMAD v6 skill names sit on `docs/governance/canonical-names.toml:170`. `scripts/removed_gate_callers.py` names a leftover caller of a removed gate.

## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| STEWRD-CAP-223 requirements check | `scripts/detectors.py:129`, `:245`; `.github/workflows/platform-ci.yml` no longer names the script | `tests/scripts/test_story_246_1_duplicate_and_finished_gates.py:158`; `pixi run -e pyforge-guild python scripts/detectors.py --scope repo --list` | pass; list omits `platform_ci_test_requirements_check` |
| STEWRD-CAP-223 citation fold | `scripts/ad_citation_check.py:500` | `tests/scripts/test_ad_citation_check.py:776` | pass |
| STEWRD-CAP-223 names fold | `docs/governance/canonical-names.toml:170` | `tests/scripts/test_canonical_names_check.py:544` | pass |
| STEWRD-CAP-223 names file | `docs/governance/canonical-names.toml:167`–`:173` | read-through; `test_eight_bmad_v6_skill_names_are_in_canonical_names` | the eight names are present |
| STEWRD-CAP-223 docs lanes | `pixi.toml:1911` `pr-preflight-lanes` depends-on | `test_docs_lanes_are_absent_from_the_preflight_lane_list` | pass |
| STEWRD-CAP-223 squash | `docs/governance/guild-roster.json:496` | read-through; `test_squash_denial_stays` | denial present |
| STEWRD-CAP-223 freeze test | file deleted | `test_freeze_and_spent_scripts_tests_are_absent` | pass |
| STEWRD-CAP-223 spent scripts test | file deleted; `tests/scripts/scripts-lib-test.txt` | same meta-test | pass |
| STEWRD-CAP-223 execution-branch finished cases | `tests/scripts/test_bmad_v7_execution_branch_page.py` | `test_execution_branch_finished_cases_are_absent_and_living_cases_stay` | finished-move case absent |
| STEWRD-CAP-223 execution-branch living cases | same file, living how-to cases | same meta-test | living cases stay |
| STEWRD-CAP-223 import guard copies | the 22 named station test files | `test_the_twenty_two_import_guard_copies_are_gone`; each station's named meta files in that station's env | pass |
| STEWRD-CAP-223 import guard kept | `src/shared/packages/pyforge-steward/tests/meta/test_object_store_seam_boundaries.py:130` | steward live suite | pass |
| STEWRD-CAP-223 platform contract | `src/platform/tests/meta/test_no_pyforge_import.py:29` | `pixi run -e platform-ci-test python -m pytest src/platform/tests/meta/test_no_pyforge_import.py` | exit 0 |
| STEWRD-CAP-223 retro guard copies | atlas, marshal, steward copies | `test_atlas_marshal_steward_retro_guards_are_gone` | pass |
| STEWRD-CAP-223 retro guard mason | `test_persona_consults_cfe.py:348`; mason skill and diagnose copies | read-through; `test_mason_retro_guards_stay` | `unsanctioned_commits` stays |
| STEWRD-CAP-223 live reruns | the 19 named `tests/scripts` files | `test_nineteen_live_tree_passes_are_gone` | pass |
| STEWRD-CAP-223 mason CFE live tests | `tests/scripts/test_cfe_rebuild_guard_check.py:961`, `:1352`; `tests/scripts/test_mason_cfe_surface_check.py:462`, `:561` | read-through; `test_mason_cfe_live_tree_tests_stay` | live-tree passes stay |
| STEWRD-CAP-223 fixture tests | fixture cases named in `FIXTURE_TESTS_STAY` | `test_fixture_tests_of_those_detectors_stay` | pass |
| STEWRD-CAP-223 caller | `scripts/removed_gate_callers.py` | `test_a_leftover_caller_of_a_removed_gate_is_named`; `test_this_checkout_has_no_leftover_caller_of_a_removed_gate` | pass |
| STEWRD-CAP-223 flag states | `src/shared/packages/pyforge-steward/src/pyforge/steward/narrowed_gates.py` | `src/shared/packages/pyforge-steward/tests/unit/test_narrowed_gates_flag.py` | pass |
| steward suites | — | `pixi run -e pyforge-steward pyforge-steward-test`; `pyforge-steward-live-test` | exit 0: 3173 passed, 4 skipped, then 33 passed; live 2651 passed, 4 skipped, then 75 passed |
| detectors-ci | — | `pixi run -e pyforge-guild detectors-ci` | exit 0 |
| warden import allowlist | `src/shared/packages/pyforge-warden/tests/meta/test_contract_surface.py:121` | `test_import_allowlist_is_live`; `pixi run -e pyforge-warden pyforge-warden-live-test` | stale entry dropped; live suite exit 0 |

`scripts/removed_gate_callers.py` is allowlisted at `scripts/spec_surface_allowlist.txt:128` because no Spec `surface:` claims that repo-root script.

Story 246.1 removed the import-guard copy from `src/shared/packages/pyforge-steward/tests/meta/test_first_portal_slice_provision_list.py`, so that file no longer names `pyforge.warden`. The Story surface listed warden tests; this build also dropped that path from warden's `IMPORT_FIXTURE_FILES` allowlist in `src/shared/packages/pyforge-warden/tests/meta/test_contract_surface.py`.

---
title: "dossier facts and live tests follow the derived pages"
ticket: 2
status: built
interactive: false
review: independent
baseline_revision: "b28a22d7b6ba69901f49d53224cd9feb19de6813"
---

# dossier facts and live tests follow the derived pages

## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| HERALD-CAP-69 dossier | `docs-site/src/loaders/dossier-loader.ts:119` | `src/shared/packages/pyforge-herald/tests/meta/test_derived_dossier_and_facts.py::test_retiring_a_capability_needs_no_dossier_edit` | pass: retiring a capability leaves dossier.yml byte-identical; derived `caps_retired` is 2 |
| HERALD-CAP-69 facts | `docs-site/scripts/pages.mts:90` | `src/shared/packages/pyforge-herald/tests/meta/test_derived_dossier_and_facts.py::test_a_pages_build_derives_facts_from_live_sources`; `src/shared/packages/pyforge-herald/tests/meta/test_agent_surface_and_changes.py::test_ac2_facts_json_is_one_object_per_facts_yaml`; `pixi run -e site pages-build` | pass: Pages build derives facts; `/facts.json` matches a fresh `--emit` |
| HERALD-CAP-69 stamps | `presentations/pyforge-herald/src/pptx/pyforge-herald-deck-2026-11-28.pptx.stamp.json` | `src/shared/packages/pyforge-herald/tests/meta/test_derived_dossier_and_facts.py::test_an_exported_artifact_keeps_its_content_hash_stamp` | pass: exported pptx stamps carry content-hash inputs |
| HERALD-CAP-69 deck | `.github/workflows/pages.yml:233` | `src/shared/packages/pyforge-herald/tests/meta/test_derived_dossier_and_facts.py::test_the_pages_workflow_runs_deck_refresh_on_schedule` | pass: schedule runs `herald deck sync-all` |
| HERALD-CAP-69 retired | `src/shared/packages/pyforge-herald/tests/unit/test_deck_history.py:61` | `src/shared/packages/pyforge-herald/tests/meta/test_derived_dossier_and_facts.py::test_the_deck_test_drops_retired_cap` | pass: deck test RULES is history-marker only |
| HERALD-CAP-69 install | `docs-site/scripts/docs-site-install.mts:36` | `src/shared/packages/pyforge-herald/tests/meta/test_derived_dossier_and_facts.py::test_a_second_install_skips_npm_ci_when_the_lockfile_matches`; `pixi run -e site docs-site-install` twice | pass: second install prints skip and does not run npm ci |
| HERALD-CAP-69 live | `src/shared/packages/pyforge-herald/tests/meta/test_dossier_cutover_claims.py` | `src/shared/packages/pyforge-herald/tests/meta/test_derived_dossier_and_facts.py::test_live_tree_tests_read_the_derived_roadmap`; live half | pass: live tests read derived facts and live ticket-tree statuses |
| HERALD-CAP-69 flag states | `src/shared/packages/pyforge-herald/src/pyforge/herald/roadmap_gate.py:18` | `src/shared/packages/pyforge-herald/tests/unit/test_roadmap_flag.py` | pass: on derives facts and dossier statuses; off keeps the hand-kept fallback |
| Must not change tickets.py | unchanged | git status | `_bmad/method/scripts/tickets.py` not in the diff |

## Checks

- targeted tests red then green: exit 1 then 0
- `pyforge-herald-test`: exit 0 (1276 passed, 3 skipped)
- `pyforge-herald-live-test`: exit 0 (950 passed; integration 5 passed)
- `pages-build`: exit 0
- `spec-surface-check`: exit 0
- `ruff`: exit 0

## Review

Independent review happens in another session. Status stays `built`.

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
| HERALD-CAP-69 facts | `docs-site/src/loaders/dossier-loader.ts:157`; `docs-site/src/loaders/herald-pages-loader.ts:72`; `docs-site/scripts/pages.mts:90` | `src/shared/packages/pyforge-herald/tests/meta/test_derived_dossier_and_facts.py::test_nested_dossier_asserts_rewrite_from_the_ticket_tree`; `::test_a_pages_build_derives_facts_from_live_sources`; `::test_derived_facts_emit_failure_fails_the_build`; `pixi run -e site pages-build` | pass: nested asserts rewrite through the loader; derived facts match emit; emit failure fails the build |
| HERALD-CAP-69 stamps | `presentations/pyforge-herald/src/pptx/pyforge-herald-deck-2026-11-28.pptx.stamp.json` | `src/shared/packages/pyforge-herald/tests/meta/test_derived_dossier_and_facts.py::test_an_exported_artifact_keeps_its_content_hash_stamp` | pass: exported pptx stamps carry content-hash inputs |
| HERALD-CAP-69 deck | `.github/workflows/pages.yml:233` | `src/shared/packages/pyforge-herald/tests/meta/test_derived_dossier_and_facts.py::test_the_pages_workflow_runs_deck_refresh_on_schedule` | pass: schedule runs `herald deck sync-all` |
| HERALD-CAP-69 retired | `src/shared/packages/pyforge-herald/tests/unit/test_deck_history.py:61` | `src/shared/packages/pyforge-herald/tests/meta/test_derived_dossier_and_facts.py::test_the_deck_test_drops_retired_cap` | pass: deck test RULES is history-marker only |
| HERALD-CAP-69 install | `docs-site/scripts/docs-site-install.mts:36` | `src/shared/packages/pyforge-herald/tests/meta/test_derived_dossier_and_facts.py::test_a_second_install_skips_npm_ci_when_the_lockfile_matches`; `pixi run -e site docs-site-install` | pass: install prints skip and does not run npm ci |
| HERALD-CAP-69 live | `src/shared/packages/pyforge-herald/tests/meta/test_dossier_cutover_claims.py:447` | `::test_every_assert_resolves_true_against_the_tree`; `::test_a_stale_typed_nested_assert_reds_unless_the_loader_rewrites_it`; live half | pass: live claims load through the loader rewrite; a planted stale nested assert reds unless rewritten |
| HERALD-CAP-69 flag states | `src/shared/packages/pyforge-herald/tests/unit/test_roadmap_flag.py:130` | `src/shared/packages/pyforge-herald/tests/unit/test_roadmap_flag.py` | pass: on rewrites nested asserts and reads derived facts; off keeps typed asserts and tracked facts |
| Must not change tickets.py | unchanged | git status | `_bmad/method/scripts/tickets.py` not in the diff |

## Checks

- targeted tests red then green: exit 1 then 0
- nested-assert mutation (walk only `asserts` keys): exit 1
- `pyforge-herald-test`: exit 0 (1276 passed, 3 skipped)
- `pyforge-herald-live-test`: exit 0 (953 passed; integration 5 passed)
- `pages-build`: exit 0
- `ruff`: exit 0

## Review

Independent review happens in another session. Status stays `built`.

---
title: "Test Architecture — pyforge-herald"
type: test-architecture
generator: bmad_tea_playwright.py
generator_version: 3.0.0
status: generated
station: herald
source_fingerprint: c89454ecbeb28b0f
story_count: 222
test_file_count: 112
coverage_target_unit: ">=80%"
coverage_target_integration: ">=70%"
---

# Test Architecture — PyForge Herald

This document is **machine-generated** by `bmad_tea_playwright.py` (v3.0.0). Do not hand-edit; re-run the generator after tickets or tests change.

## Executive Summary

- **Station:** `pyforge-herald`
- **Source:** the initiative's ticket tree (`pyforge.core.ticket_tree`), and each ticket's declared surface
- **Stories parsed:** 222
- **Epics parsed:** 77
- **Test files inventoried:** 112 under `src/shared/packages/pyforge-herald/tests/`
- **Frameworks:** pytest (unit/integration/meta) + Playwright where present
- **Coverage targets:** unit ≥80%, integration ≥70% (gated by Story 19.3)
- **Source fingerprint:** `c89454ecbeb28b0f`

## Risk Assessment

### High-risk epics

- Epic 4: Watch — poll, backoff, halt
- Epic 6: Foundation — CLI architecture & shared infrastructure
- Epic 8: Moment 2 — progress visibility
- Epic 9: Moment 3 — success proclamation
- Epic 10: Moment 4 — operations notices
- Epic 11: Integration testing & automation reliability
- Epic 13: The live backend — a ship records itself
- Epic 19: Herald in effect (fleet readiness 2026-09-09)
- Epic 35: Phase 4+5 of the deferral burn-down: herald's open medium and low deferrals

### Medium-risk epics

- Epic 1: Foundation — package spine & transport
- Epic 2: Deck pull — prototype, marp, bundle
- Epic 3: Deck status & stale-mirror detection
- Epic 5: Export push-back
- Epic 12: Documentation & operator experience
- Epic 14: A deck is proven to look right
- Epic 15: Editable decks — the PowerPoint-native pipeline
- Epic 16: Exporter hook spec
- Epic 17: Herald owns its skill, persona, and one portal job
- Epic 18: Herald renders, announces and slides with the suite
- Epic 21: The whole deck family moves together (spec-deck-family-lockstep)
- Epic 22: The public Pages root is one dossier (spec-pyforge-pages)
- Epic 23: The Design sync loop — one command keeps every twin and its family true (spec-design-sync-loop)
- Epic 25: Herald runs from the Guild env (spec-pyforge-herald HERALD-CAP-51)
- Epic 26: The dossier states the cutover's control plane (spec-python-foundry-cutover fnd:CUTOVR-CAP-14)
- Epic 28: Each deck keeps one current version of each export (spec-pyforge-herald HERALD-CAP-53)
- Epic 29: Each current export is also kept in object storage (spec-pyforge-herald HERALD-CAP-54)
- Epic 30: A deck is readable in the browser from its HTML twin (spec-pyforge-herald HERALD-CAP-55)
- Epic 32: A deck exports as a native, editable .pptx through pptxgenjs-plus (spec-pyforge-herald HERALD-CAP-57)
- Epic 33: The genesis deck counts archived Dreams where they now live (spec-one-chain-per-station CHNSTN-CAP-11)
- Epic 34: Herald cites the deck how-to, not the retiring intake stub (spec-one-chain-per-station CHNSTN-CAP-11)
- Epic 36: The CI live demo retires to the archive once a ship records itself locally
- Epic 37: The host's Django pages load without herald installed
- Epic 38: django-herald passes the lint gate
- Epic 39: The dossier shows which CI surfaces are not live (spec-pyforge-herald HERALD-CAP-59)
- Epic 41: Pages hygiene before the rework (fix under spec-pyforge-herald HERALD-CAP-52 and HERALD-CAP-44; no CAP)
- Epic 42: The Pages site shows the fleet and the guild, and builds for any host without a flag (spec-pyforge-herald HERALD-CAP-60)
- Epic 46: The herald PRD's FR arrows name the capabilities the Spec carries
- Epic 47: The herald Spec's capability text is whole again (spec-one-chain-per-station CHNSTN-CAP-5 amended, CAP-3)
- Epic 48: The archived herald Dreams live in one archive home (spec-one-chain-per-station:CHNSTN-CAP-11)
- Epic 49: The absorbed herald Spec folders live in one archive home (spec-one-chain-per-station:CHNSTN-CAP-11)
- Epic 52: Herald's suite and package stand as an oracle a second root can run (relay of spec-pyforge-steward:STEWRD-CAP-175; no herald CAP)
- Epic 51: The dossier's figures are counted and its cutover claims are bound to the ledgers (spec-pyforge-herald HERALD-CAP-46; spec-python-foundry-cutover:CUTOVR-CAP-14)
- Epic 53: The Pages site reads as one product (spec-pyforge-herald HERALD-CAP-63)
- Epic 54: deck pull --commit commits, and three CLI defects close (spec-pyforge-herald HERALD-CAP-1, HERALD-CAP-4, HERALD-CAP-11, HERALD-CAP-12, HERALD-CAP-13, HERALD-CAP-38, HERALD-CAP-54)
- Epic 55: The dossier states the present (spec-pyforge-herald HERALD-CAP-64; HERALD-CAP-46 amended)
- Epic 56: Herald's exit codes are held to their declared domain (spec-pyforge-steward:STEWRD-CAP-184; spec-pyforge-herald HERALD-CAP-62, HERALD-CAP-13)
- Epic 57: Herald's verbs take both spellings for JSON (spec-pyforge-steward:STEWRD-CAP-185)
- Epic 58: Herald's suite runs under xdist, its site builds in one worker (spec-pyforge-steward:STEWRD-CAP-175)
- Epic 60: Herald's build groups hold only the builds their tests share (spec-pyforge-steward:STEWRD-CAP-175)
- Epic 62: Herald's two-builds test names what differs (spec-pyforge-steward:STEWRD-CAP-175)
- Epic 63: Herald's site-shell group holds only its own build (spec-pyforge-steward:STEWRD-CAP-175)
- Epic 64: Herald's site builds write Pagefind's files whole under load (spec-pyforge-steward:STEWRD-CAP-175)
- Epic 65: Herald's glossary names the audit's vocabulary (no capability text moves)
- Epic 66: Herald's skill citations are checked at their lines (no capability text moves)
- Epic 68: The posters are published and a weekly check keeps watch (spec-pyforge-herald HERALD-CAP-66, amended 2026-11-29)
- Epic 69: Every version of a deck's outputs stays reachable (spec-pyforge-herald HERALD-CAP-67)
- Epic 70: The deferral burn-down closes what is done and fixes what is small
- Epic 71: A stale bytecode directory does not fail the retired-transport test (spec-pyforge-herald HERALD-CAP-4 and HERALD-CAP-25, retired 2026-11-28; no capability text moves)
- Epic 72: Herald's test builds stop repeating a build they already made (spec-pyforge-steward:STEWRD-CAP-175)
- Epic 73: Herald's tests stop recompiling what node loads (spec-pyforge-steward:STEWRD-CAP-175)
- Epic 75: Herald's converted history passes v7's rules (spec-pyforge-steward:STEWRD-CAP-200)
- Epic 76: The pyforge-pipeline-workbench product gets a public face: a deck, a poster and docs pages (HERALD-CAP-68)
- Epic 77: Herald renders derived pages at build time (HERALD-CAP-69)

### Low-risk epics

- Epic 7: Foundation — web surface
- Epic 20: The deck family stays current (spec-deck-family-currency)
- Epic 24: What Epic 23's four landings deferred (spec-pyforge-herald HERALD-CAP-48..50)
- Epic 27: The docs site matches BMAD-METHOD's pattern (spec-pyforge-herald HERALD-CAP-52)
- Epic 31: The docs site deploys to a second host from the same artifact (spec-pyforge-herald HERALD-CAP-56)
- Epic 40: The docs site and the herald pages share one menu (spec-pyforge-herald HERALD-CAP-58)
- Epic 43: One generator renders the whole Pages site (spec-pyforge-herald HERALD-CAP-61)
- Epic 44: Every docs page renders its body and its links resolve (fix under spec-pyforge-herald HERALD-CAP-52; no CAP)
- Epic 45: Herald's built-site tests install docs-site first, in preflight and CI (fix under spec-pyforge-herald HERALD-CAP-61; no CAP)
- Epic 50: The herald Spec says what is true (cutover readiness; spec-pyforge-herald HERALD-CAP-62)
- Epic 59: Herald's site builds run side by side, each worker in its own copy of docs-site (spec-pyforge-steward:STEWRD-CAP-175)
- Epic 61: Herald's test builds keep the docs pages they already rendered (spec-pyforge-steward:STEWRD-CAP-175)
- Epic 67: Herald's outputs state the present and stay current (spec-pyforge-herald HERALD-CAP-65, HERALD-CAP-66; HERALD-CAP-1, HERALD-CAP-8, HERALD-CAP-9, HERALD-CAP-14, HERALD-CAP-15, HERALD-CAP-20..HERALD-CAP-23, HERALD-CAP-30, HERALD-CAP-32, HERALD-CAP-33, HERALD-CAP-35, HERALD-CAP-36, HERALD-CAP-51, HERALD-CAP-55 amended; CAP-4, CAP-17, CAP-24, CAP-25, CAP-29, CAP-31, CAP-34, CAP-48, CAP-50 retired)
- Epic 74: Herald's pages, facts and checks read the ticket tree (spec-pyforge-herald HERALD-CAP-15, HERALD-CAP-46, HERALD-CAP-60, HERALD-CAP-62, HERALD-CAP-65 and HERALD-CAP-66 amended; CAP-64 realized)

## Test Inventory

| Relative path | Level | Linked stories |
|---------------|-------|----------------|
| `src/shared/packages/pyforge-herald/tests/integration/test_pptx_native_render.py` | integration | 52.1 |
| `src/shared/packages/pyforge-herald/tests/meta/test_agent_surface_and_changes.py` | meta | 51.2, 52.1, 59.1, 60.1, 61.1, 72.1, 74.5 |
| `src/shared/packages/pyforge-herald/tests/meta/test_build_cache.py` | meta | 72.1 |
| `src/shared/packages/pyforge-herald/tests/meta/test_build_temp_root.py` | meta | 73.1 |
| `src/shared/packages/pyforge-herald/tests/meta/test_built_site_tests_install_first.py` | meta | 52.1 |
| `src/shared/packages/pyforge-herald/tests/meta/test_deck_facts_once_per_run.py` | meta | none observed |
| `src/shared/packages/pyforge-herald/tests/meta/test_deck_lockfiles_current.py` | meta | 52.1 |
| `src/shared/packages/pyforge-herald/tests/meta/test_deck_qa_pixi_task.py` | meta | 52.1 |
| `src/shared/packages/pyforge-herald/tests/meta/test_deck_registry_sections.py` | meta | 52.1 |
| `src/shared/packages/pyforge-herald/tests/meta/test_deck_store_import_boundary.py` | meta | 52.1 |
| `src/shared/packages/pyforge-herald/tests/meta/test_deck_sync_all_pixi_task.py` | meta | 52.1 |
| `src/shared/packages/pyforge-herald/tests/meta/test_deck_working_set.py` | meta | 52.1 |
| `src/shared/packages/pyforge-herald/tests/meta/test_derived_dossier_and_facts.py` | meta | none observed |
| `src/shared/packages/pyforge-herald/tests/meta/test_docs_site.py` | meta | 52.1 |
| `src/shared/packages/pyforge-herald/tests/meta/test_docs_site_imports_tracked.py` | meta | 52.1 |
| `src/shared/packages/pyforge-herald/tests/meta/test_docs_site_validators.py` | meta | 52.1 |
| `src/shared/packages/pyforge-herald/tests/meta/test_docsite_zero_origin.py` | meta | 52.1 |
| `src/shared/packages/pyforge-herald/tests/meta/test_dossier_cutover_claims.py` | meta | 51.2, 74.2 |
| `src/shared/packages/pyforge-herald/tests/meta/test_dossier_golden.py` | meta | 52.1 |
| `src/shared/packages/pyforge-herald/tests/meta/test_exit_codes_match_the_exit_declaration.py` | meta | 56.1 |
| `src/shared/packages/pyforge-herald/tests/meta/test_herald_pages_model.py` | meta | 52.1 |
| `src/shared/packages/pyforge-herald/tests/meta/test_marketplace_mount.py` | meta | 52.1 |
| `src/shared/packages/pyforge-herald/tests/meta/test_no_store_path_literals.py` | meta | 74.1, 74.2, 74.3, 74.4, 75.3 |
| `src/shared/packages/pyforge-herald/tests/meta/test_node_compile_cache.py` | meta | 73.1 |
| `src/shared/packages/pyforge-herald/tests/meta/test_one_generator.py` | meta | 51.1, 52.1, 59.1, 60.1, 62.1, 72.1, 74.2 |
| `src/shared/packages/pyforge-herald/tests/meta/test_pages_artifact.py` | meta | 52.1 |
| `src/shared/packages/pyforge-herald/tests/meta/test_pages_site_url.py` | meta | 52.1 |
| `src/shared/packages/pyforge-herald/tests/meta/test_portal_deck_status.py` | meta | 52.1 |
| `src/shared/packages/pyforge-herald/tests/meta/test_portal_herald_guard.py` | meta | 52.1 |
| `src/shared/packages/pyforge-herald/tests/meta/test_portal_import_boundary.py` | meta | 52.1 |
| `src/shared/packages/pyforge-herald/tests/meta/test_poster_history.py` | meta | none observed |
| `src/shared/packages/pyforge-herald/tests/meta/test_pptx_native_driver_has_no_literals.py` | meta | none observed |
| `src/shared/packages/pyforge-herald/tests/meta/test_pptx_native_live_decks.py` | meta | 52.1 |
| `src/shared/packages/pyforge-herald/tests/meta/test_preflight_pages_lane.py` | meta | 52.1 |
| `src/shared/packages/pyforge-herald/tests/meta/test_public_contract.py` | meta | 50.3, 74.5 |
| `src/shared/packages/pyforge-herald/tests/meta/test_release_comms_routing.py` | meta | 52.1, 74.5 |
| `src/shared/packages/pyforge-herald/tests/meta/test_roadmap.py` | meta | 74.1, 75.3 |
| `src/shared/packages/pyforge-herald/tests/meta/test_site_builders_share_a_worker.py` | meta | 58.1, 59.1, 63.1 |
| `src/shared/packages/pyforge-herald/tests/meta/test_site_shell.py` | meta | 63.1, 74.2 |
| `src/shared/packages/pyforge-herald/tests/meta/test_skf_skill_and_persona.py` | meta | 52.1, 74.5, 74.7, 75.3 |
| `src/shared/packages/pyforge-herald/tests/meta/test_slides_generator_routing.py` | meta | 52.1, 74.5 |
| `src/shared/packages/pyforge-herald/tests/meta/test_twins_zero_origin.py` | meta | 52.1 |
| `src/shared/packages/pyforge-herald/tests/meta/test_v7_present_wording.py` | meta | 74.6 |
| `src/shared/packages/pyforge-herald/tests/unit/test_auth.py` | unit | 56.1 |
| `src/shared/packages/pyforge-herald/tests/unit/test_ci_surfaces_import_boundary.py` | unit | 52.1 |
| `src/shared/packages/pyforge-herald/tests/unit/test_ci_surfaces_steward_schema_contract.py` | unit | 52.1 |
| `src/shared/packages/pyforge-herald/tests/unit/test_ci_surfaces_tile_flag.py` | unit | none observed |
| `src/shared/packages/pyforge-herald/tests/unit/test_ci_surfaces_tile_flag_states.py` | unit | 52.1 |
| `src/shared/packages/pyforge-herald/tests/unit/test_claims.py` | unit | 54.1 |
| `src/shared/packages/pyforge-herald/tests/unit/test_cli_deck_currency.py` | unit | none observed |
| `src/shared/packages/pyforge-herald/tests/unit/test_cli_deck_qa.py` | unit | 71.1 |
| `src/shared/packages/pyforge-herald/tests/unit/test_cli_dispatch.py` | unit | none observed |
| `src/shared/packages/pyforge-herald/tests/unit/test_cli_epic13.py` | unit | none observed |
| `src/shared/packages/pyforge-herald/tests/unit/test_cli_epic6.py` | unit | 52.1 |
| `src/shared/packages/pyforge-herald/tests/unit/test_cli_json_output.py` | unit | none observed |
| `src/shared/packages/pyforge-herald/tests/unit/test_cli_notice_epic10.py` | unit | 54.1 |
| `src/shared/packages/pyforge-herald/tests/unit/test_cli_progress.py` | unit | 54.1 |
| `src/shared/packages/pyforge-herald/tests/unit/test_cli_refresh_verbs.py` | unit | none observed |
| `src/shared/packages/pyforge-herald/tests/unit/test_cli_success.py` | unit | 54.1 |
| `src/shared/packages/pyforge-herald/tests/unit/test_cli_sync_all.py` | unit | none observed |
| `src/shared/packages/pyforge-herald/tests/unit/test_db.py` | unit | none observed |
| `src/shared/packages/pyforge-herald/tests/unit/test_deck_currency_live.py` | unit | none observed |
| `src/shared/packages/pyforge-herald/tests/unit/test_deck_exports_handlers.py` | unit | 54.1 |
| `src/shared/packages/pyforge-herald/tests/unit/test_deck_history.py` | unit | 67.7, 74.4, 74.5 |
| `src/shared/packages/pyforge-herald/tests/unit/test_deck_pipeline.py` | unit | 54.1 |
| `src/shared/packages/pyforge-herald/tests/unit/test_deck_publish.py` | unit | none observed |
| `src/shared/packages/pyforge-herald/tests/unit/test_deck_publish_flag.py` | unit | none observed |
| `src/shared/packages/pyforge-herald/tests/unit/test_deck_publish_twins.py` | unit | none observed |
| `src/shared/packages/pyforge-herald/tests/unit/test_deck_qa.py` | unit | none observed |
| `src/shared/packages/pyforge-herald/tests/unit/test_deck_store.py` | unit | none observed |
| `src/shared/packages/pyforge-herald/tests/unit/test_deck_twins_handlers.py` | unit | none observed |
| `src/shared/packages/pyforge-herald/tests/unit/test_deck_versions.py` | unit | none observed |
| `src/shared/packages/pyforge-herald/tests/unit/test_deck_viewer_publish_flag.py` | unit | none observed |
| `src/shared/packages/pyforge-herald/tests/unit/test_docs_site_nav.py` | unit | 52.1 |
| `src/shared/packages/pyforge-herald/tests/unit/test_docs_site_shelf_loader.py` | unit | 52.1 |
| `src/shared/packages/pyforge-herald/tests/unit/test_dossier_structure.py` | unit | 52.1, 74.2, 74.5 |
| `src/shared/packages/pyforge-herald/tests/unit/test_errors.py` | unit | none observed |
| `src/shared/packages/pyforge-herald/tests/unit/test_evidence.py` | unit | none observed |
| `src/shared/packages/pyforge-herald/tests/unit/test_export_plugins.py` | unit | none observed |
| `src/shared/packages/pyforge-herald/tests/unit/test_export_progress_snapshot.py` | unit | none observed |
| `src/shared/packages/pyforge-herald/tests/unit/test_export_web_snapshot.py` | unit | none observed |
| `src/shared/packages/pyforge-herald/tests/unit/test_history.py` | unit | none observed |
| `src/shared/packages/pyforge-herald/tests/unit/test_integration_epic11.py` | unit | none observed |
| `src/shared/packages/pyforge-herald/tests/unit/test_local_ship.py` | unit | 52.2, 54.1 |
| `src/shared/packages/pyforge-herald/tests/unit/test_notices.py` | unit | 54.1 |
| `src/shared/packages/pyforge-herald/tests/unit/test_pages_astro_differences_report.py` | unit | 62.1 |
| `src/shared/packages/pyforge-herald/tests/unit/test_performance_epic11.py` | unit | none observed |
| `src/shared/packages/pyforge-herald/tests/unit/test_pptx_native.py` | unit | 52.1 |
| `src/shared/packages/pyforge-herald/tests/unit/test_pptx_native_flag.py` | unit | 52.1 |
| `src/shared/packages/pyforge-herald/tests/unit/test_pptx_pipeline.py` | unit | none observed |
| `src/shared/packages/pyforge-herald/tests/unit/test_progress.py` | unit | none observed |
| `src/shared/packages/pyforge-herald/tests/unit/test_published_record.py` | unit | none observed |
| `src/shared/packages/pyforge-herald/tests/unit/test_published_record_live.py` | unit | none observed |
| `src/shared/packages/pyforge-herald/tests/unit/test_refresh.py` | unit | none observed |
| `src/shared/packages/pyforge-herald/tests/unit/test_registry.py` | unit | none observed |
| `src/shared/packages/pyforge-herald/tests/unit/test_reliability_epic11.py` | unit | none observed |
| `src/shared/packages/pyforge-herald/tests/unit/test_roadmap_flag.py` | unit | none observed |
| `src/shared/packages/pyforge-herald/tests/unit/test_scheduler.py` | unit | none observed |
| `src/shared/packages/pyforge-herald/tests/unit/test_shelf_docs_loader_reuse.py` | unit | 61.1 |
| `src/shared/packages/pyforge-herald/tests/unit/test_site_shell_flag_states.py` | unit | none observed |
| `src/shared/packages/pyforge-herald/tests/unit/test_smoke.py` | unit | none observed |
| `src/shared/packages/pyforge-herald/tests/unit/test_stamps.py` | unit | none observed |
| `src/shared/packages/pyforge-herald/tests/unit/test_station_api.py` | unit | none observed |
| `src/shared/packages/pyforge-herald/tests/unit/test_status_pages_flag_states.py` | unit | 52.1, 74.2 |
| `src/shared/packages/pyforge-herald/tests/unit/test_story_19_4_warden_deck.py` | unit | 19.4, 52.1 |
| `src/shared/packages/pyforge-herald/tests/unit/test_sync_all.py` | unit | none observed |
| `src/shared/packages/pyforge-herald/tests/unit/test_tests_name_no_retired_path.py` | unit | 74.5 |
| `src/shared/packages/pyforge-herald/tests/unit/test_twins.py` | unit | none observed |
| `src/shared/packages/pyforge-herald/tests/unit/test_verify_claims_emit.py` | unit | 51.1, 52.1, 74.2 |
| `src/shared/packages/pyforge-herald/tests/unit/test_webhook.py` | unit | 54.1 |
| `src/shared/packages/pyforge-herald/tests/unit/test_webhook_host.py` | unit | none observed |
| `src/shared/packages/pyforge-herald/tests/unit/test_webhook_live_smoke.py` | unit | none observed |

## Story Coverage Matrix

| Story | Title | Linked test files |
|-------|-------|-------------------|
| 1.1 | Package scaffold for pyforge herald | none observed |
| 1.2 | Transport port primary mcp client adapter the transport spike | none observed |
| 1.3 | Fallback transport adapter | none observed |
| 1.4 | Bridge core skeleton state errors determinism boundary | none observed |
| 1.5 | Registry module readme design project | none observed |
| 1.6 | Herald deck seed slug | none observed |
| 2.1 | Herald deck pull slug prototype pull with etag short circuit | none observed |
| 2.2 | Commit opt in | none observed |
| 2.3 | Marp source pull | none observed |
| 2.4 | Standalone bundle pull | none observed |
| 3.1 | Herald deck status slug | none observed |
| 3.2 | Stale hand mirror detection | none observed |
| 4.1 | Poll loop with quiescence debounce | none observed |
| 4.2 | Idle backoff | none observed |
| 4.3 | Halt on auth error | none observed |
| 5.1 | Push regenerated exports with etag guard | none observed |
| 5.2 | Conflict refusal on export push | none observed |
| 6.1 | Implement Herald CLI Dispatcher | none observed |
| 6.2 | Implement Shared Argument Conventions | none observed |
| 6.3 | Implement CLI Authentication & Authorization | none observed |
| 6.4 | Implement Evidence Link Validation Protocol (Shared Infrastructure) | none observed |
| 6.5 | CLI Help & First-Day Usability (Inline) | none observed |
| 7.1 | Design & Implement Web Layout (Header, Tabs, Sidebar, Responsive) | none observed |
| 7.2 | Implement Web Tooltips & Inline Help | none observed |
| 8.1 | Implement Progress Data Model & Database Schema | none observed |
| 8.2 | Implement On-Ship Webhook & Weekly Cron Automation | none observed |
| 8.3 | Implement Progress CLI (`herald progress` subcommand) | none observed |
| 8.4 | Implement Progress Web Tab | none observed |
| 9.1 | Implement Claim Data Model & Database Schema | none observed |
| 9.2 | Implement Auto-Extract & Operator Review Gate | none observed |
| 9.3 | Implement Success CLI | none observed |
| 9.4 | Implement Success Web Archive | none observed |
| 9.5 | Implement Evidence Validation (Sync + Async) | none observed |
| 10.1 | Notice Data Model & Archive Storage | none observed |
| 10.2 | Notice Authoring Workflow (CLI) | none observed |
| 10.3 | Notice Archive & Redirects | none observed |
| 10.4 | Notice CLI | none observed |
| 10.5 | Operations Web Tab | none observed |
| 10.6 | Notice Lifecycle | none observed |
| 11.1 | Integration Testing (CLI + Web + Automation) | none observed |
| 11.2 | Automation Reliability | none observed |
| 11.3 | Evidence Linking (Cross-Moment) | none observed |
| 11.4 | Performance Testing | none observed |
| 12.1 | CLI Runbooks & Troubleshooting | none observed |
| 12.2 | Web Surface UX Guide | none observed |
| 12.3 | Operator Runbook | none observed |
| 12.4 | Automation Troubleshooting Guide | none observed |
| 13.1 | The state layer survives a second writer | none observed |
| 13.2 | The serverless-intermediate decision, recorded | none observed |
| 13.3 | DB-backed storage behind the existing seam, with migrations | none observed |
| 13.4 | The webhook endpoint CI calls | none observed |
| 13.5 | The scheduler enforces what was displayed | none observed |
| 13.6 | A ship records itself, end to end | none observed |
| 14.1 | Gate report interface | none observed |
| 14.2 | Headless render gate | none observed |
| 14.3 | Image slot scan | none observed |
| 15.1 | Template-parse-then-fill produces a genuinely editable deck | none observed |
| 15.2 | Dense content renders as shapes that fit | none observed |
| 16.1 | Extract deck/export format plugins | none observed |
| 17.1 | SKF domain skill and BMAD persona for herald | none observed |
| 17.2 | First portal slice — deck status for one slug | none observed |
| 18.1 | The first station video renders from Herald's studio | none observed |
| 18.2 | Release comms go through `bmad-os-changelog` and `-social` | none observed |
| 18.3 | `slides-generator` is herald-wielded | none observed |
| 19.1 | The webhook routes move onto the station API seam | none observed |
| 19.2 | One real ship records itself against a persistent store | none observed |
| 19.3 | The deck-QA gate gets a caller | none observed |
| 19.4 | One real station deck renders through the pptx pipeline | `src/shared/packages/pyforge-herald/tests/unit/test_story_19_4_warden_deck.py` |
| 20.1 | The standard has one home and the deck spec points to it | none observed |
| 20.2 | `deck-facts` derives a per-deck fact ledger and checks a poster against it | none observed |
| 20.3 | PyForge Atlas poster rebuilt to the standard from its ledger | none observed |
| 20.4 | PyForge Doctor poster rebuilt to the standard from its ledger | none observed |
| 20.5 | PyForge Herald poster rebuilt to the standard from its ledger | none observed |
| 20.6 | PyForge Marshal poster rebuilt to the standard from its ledger | none observed |
| 20.7 | PyForge Mason poster rebuilt to the standard from its ledger | none observed |
| 20.8 | PyForge Scribe poster rebuilt to the standard from its ledger | none observed |
| 20.9 | PyForge Steward poster rebuilt to the standard from its ledger | none observed |
| 20.10 | Warden poster rebuilt to the standard from its ledger | none observed |
| 20.11 | PyForge Genesis poster rebuilt to the standard from its ledger | none observed |
| 20.12 | The Canopy poster re-derived and its Design project created | none observed |
| 20.13 | The bridge sees the family — `herald deck status` reports all ten linked | none observed |
| 20.14 | `deck-facts --refresh` rewrites stale marked literals from the ledger | none observed |
| 21.1 | `deck-trio` derives the Infographic head from the standalone | none observed |
| 21.2 | `deck-trio` derives the Infographic Deck from the standalone | none observed |
| 21.3 | `deck-facts` refreshes every marked surface, not just the poster | none observed |
| 21.4 | The ten decks' trios re-derived, refreshed and pushed | none observed |
| 21.5 | The exec summaries and the export set follow the same ledger | none observed |
| 21.6 | unity-data-stack rebuilt to the standard | none observed |
| 21.7 | wasm-analytics-stack rebuilt to the standard | none observed |
| 21.8 | deckcraft rebuilt to the standard | none observed |
| 21.9 | presenton-pixi-image rebuilt to the standard | none observed |
| 21.10 | The registry sees all fourteen decks | none observed |
| 21.11 | One deck proves the Design loop end to end | none observed |
| 21.12 | The transport speaks the `mcp` SDK it actually has pinned | none observed |
| 22.1 | The dossier is the source and Pages is a render | none observed |
| 23.1 | The account is enumerated and reconciled against the registry | none observed |
| 23.2 | Every presentation has a local twin; design systems are mirrored as libraries | none observed |
| 23.3 | The `.potx` path — template-filled PowerPoints, and every derived file stamped | none observed |
| 23.4 | PowerPoints push back, and every push proves itself | none observed |
| 23.5 | The family is browsable and downloadable on Pages | none observed |
| 23.6 | One command, idempotent, reported | none observed |
| 24.1 | The windowed Design read never loops on a stalled window | none observed |
| 24.2 | The docsite has a PR gate | none observed |
| 24.3 | The second `sync-all` run is proven unchanged on a real deck | none observed |
| 25.1 | The deck pipeline runs from the Guild env | none observed |
| 26.1 | The dossier reads the A→B cutover as control-plane fact | none observed |
| 27.1 | The docs shelf builds as a Starlight site in place | none observed |
| 27.2 | One Pages artifact carries the docs site, the dossier and the dashboard | none observed |
| 27.3 | The sidebar is generated from docs/map.yaml order | none observed |
| 27.4 | The docs validators gate every PR | none observed |
| 27.5 | pr-preflight runs the Pages build check only when docsite-check.yml's paths c... | none observed |
| 27.6 | The docs site builds from a clean checkout | none observed |
| 28.1 | Each deck keeps one current version of each export | none observed |
| 28.2 | A new export replaces the version it supersedes | none observed |
| 29.1 | herald deck publish puts each current export in the object store | none observed |
| 29.2 | The published exports are listed and streamed behind the herald role | none observed |
| 30.1 | A deck's HTML twins are self-contained and published | none observed |
| 30.2 | The herald portal shows a deck in the browser from its HTML twin | none observed |
| 30.3 | Every React deck's fonts resolve from npm and its lock installs | none observed |
| 31.1 | The Pages artifact builds for the host that deploys it | none observed |
| 31.2 | How to deploy the docs site to GitHub Enterprise Pages | none observed |
| 31.3 | The public Pages build loads no third-party resource from herald's own pages | none observed |
| 32.1 | A deck exports as a native, editable pptx through pptxgenjs-plus | none observed |
| 32.2 | The native pptx export carries every speaker note and every text block | none observed |
| 32.3 | The native pptx export takes its fonts, colours and spacing from the design t... | none observed |
| 33.1 | deck-facts counts Dreams under the archive too | none observed |
| 34.1 | Herald cites the deck how-to, not the intake stub | none observed |
| 35.1 | The deck transport, sync-all, deck tooling and docs site close their open def... | none observed |
| 35.2 | The docs-site checks and the sync-proof row close on real evidence | none observed |
| 36.1 | The CI live-demo workflow moves to the archive and its readers follow | none observed |
| 37.1 | The herald portal loads without herald and says why | none observed |
| 38.1 | django-herald is lint-clean and leaves the not-yet-clean list | none observed |
| 39.1 | The dossier tile shows every CI surface that is not live | none observed |
| 40.1 | The docs home links the herald pages from its left menu and a shared top menu | none observed |
| 41.1 | The Pages hygiene before the rework | none observed |
| 42.1 | The fleet board and guild status pages render at build | none observed |
| 42.2 | The Kedro-Viz mount is an artifact handoff that tolerates absence | none observed |
| 42.3 | The second host needs no flag | none observed |
| 42.4 | The status pages pin their snapshot lines | none observed |
| 43.1 | Astro renders the dossier from dossier.yml | none observed |
| 43.2 | The overview, gallery and deck family pages are Astro pages | none observed |
| 43.3 | Astro assembles the artifact: mounts, redirects and search | none observed |
| 43.4 | Fonts and theme come from one design system | none observed |
| 43.5 | Every number is measured, and every page says what built it | none observed |
| 43.6 | Agents and the changes feed read the site | none observed |
| 43.7 | docsite/ retires and one generator remains | none observed |
| 44.1 | Every docs page renders its body and its links resolve | none observed |
| 45.1 | Herald's built-site tests install docs-site first, in preflight and CI | none observed |
| 46.1 | Every herald PRD FR arrow names the Spec capability that realizes it | none observed |
| 47.1 | The herald Spec's fold-cut capability text is restored | none observed |
| 48.1 | Herald's ten archived Dreams leave the live tree, and deck-facts reads a deck... | none observed |
| 49.1 | Herald's absorbed Spec folders move to the archive home | none observed |
| 50.1 | Every herald capability's marker and text say what is true | none observed |
| 50.2 | The herald Spec has its Constraints, Non-goals and Assumptions again, and the... | none observed |
| 50.3 | Herald's public contract is one companion, and a meta-test holds the code to it | `src/shared/packages/pyforge-herald/tests/meta/test_public_contract.py` |
| 50.4 | Herald's source comments and docstrings cite the folded Spec's capability ids | none observed |
| 51.1 | No dossier figure is typed: every stats band and the scale table are counted ... | `src/shared/packages/pyforge-herald/tests/meta/test_one_generator.py`, `src/shared/packages/pyforge-herald/tests/unit/test_verify_claims_emit.py` |
| 51.2 | The dossier's cutover claims, herald section and stale prose are true today, ... | `src/shared/packages/pyforge-herald/tests/meta/test_agent_surface_and_changes.py`, `src/shared/packages/pyforge-herald/tests/meta/test_dossier_cutover_claims.py` |
| 52.1 | Herald's live-tree readers carry the live_tree marker | `src/shared/packages/pyforge-herald/tests/integration/test_pptx_native_render.py`, `src/shared/packages/pyforge-herald/tests/meta/test_agent_surface_and_changes.py`, `src/shared/packages/pyforge-herald/tests/meta/test_built_site_tests_install_first.py`, `src/shared/packages/pyforge-herald/tests/meta/test_deck_lockfiles_current.py`, `src/shared/packages/pyforge-herald/tests/meta/test_deck_qa_pixi_task.py`, `src/shared/packages/pyforge-herald/tests/meta/test_deck_registry_sections.py`, `src/shared/packages/pyforge-herald/tests/meta/test_deck_store_import_boundary.py`, `src/shared/packages/pyforge-herald/tests/meta/test_deck_sync_all_pixi_task.py`, `src/shared/packages/pyforge-herald/tests/meta/test_deck_working_set.py`, `src/shared/packages/pyforge-herald/tests/meta/test_docs_site.py`, `src/shared/packages/pyforge-herald/tests/meta/test_docs_site_imports_tracked.py`, `src/shared/packages/pyforge-herald/tests/meta/test_docs_site_validators.py`, `src/shared/packages/pyforge-herald/tests/meta/test_docsite_zero_origin.py`, `src/shared/packages/pyforge-herald/tests/meta/test_dossier_golden.py`, `src/shared/packages/pyforge-herald/tests/meta/test_herald_pages_model.py`, `src/shared/packages/pyforge-herald/tests/meta/test_marketplace_mount.py`, `src/shared/packages/pyforge-herald/tests/meta/test_one_generator.py`, `src/shared/packages/pyforge-herald/tests/meta/test_pages_artifact.py`, `src/shared/packages/pyforge-herald/tests/meta/test_pages_site_url.py`, `src/shared/packages/pyforge-herald/tests/meta/test_portal_deck_status.py`, `src/shared/packages/pyforge-herald/tests/meta/test_portal_herald_guard.py`, `src/shared/packages/pyforge-herald/tests/meta/test_portal_import_boundary.py`, `src/shared/packages/pyforge-herald/tests/meta/test_pptx_native_live_decks.py`, `src/shared/packages/pyforge-herald/tests/meta/test_preflight_pages_lane.py`, `src/shared/packages/pyforge-herald/tests/meta/test_release_comms_routing.py`, `src/shared/packages/pyforge-herald/tests/meta/test_skf_skill_and_persona.py`, `src/shared/packages/pyforge-herald/tests/meta/test_slides_generator_routing.py`, `src/shared/packages/pyforge-herald/tests/meta/test_twins_zero_origin.py`, `src/shared/packages/pyforge-herald/tests/unit/test_ci_surfaces_import_boundary.py`, `src/shared/packages/pyforge-herald/tests/unit/test_ci_surfaces_steward_schema_contract.py`, `src/shared/packages/pyforge-herald/tests/unit/test_ci_surfaces_tile_flag_states.py`, `src/shared/packages/pyforge-herald/tests/unit/test_cli_epic6.py`, `src/shared/packages/pyforge-herald/tests/unit/test_docs_site_nav.py`, `src/shared/packages/pyforge-herald/tests/unit/test_docs_site_shelf_loader.py`, `src/shared/packages/pyforge-herald/tests/unit/test_dossier_structure.py`, `src/shared/packages/pyforge-herald/tests/unit/test_pptx_native.py`, `src/shared/packages/pyforge-herald/tests/unit/test_pptx_native_flag.py`, `src/shared/packages/pyforge-herald/tests/unit/test_status_pages_flag_states.py`, `src/shared/packages/pyforge-herald/tests/unit/test_story_19_4_warden_deck.py`, `src/shared/packages/pyforge-herald/tests/unit/test_verify_claims_emit.py` |
| 52.2 | Herald's landing record names this checkout's forge, and its package names Py... | `src/shared/packages/pyforge-herald/tests/unit/test_local_ship.py` |
| 53.1 | Every page carries the one header, and dark is the default | none observed |
| 53.2 | Every page reads at phone width and names itself | none observed |
| 53.3 | Kedro-Viz opens under the site header, with a way back | none observed |
| 54.1 | herald deck pull --commit commits, and three CLI defects are closed | `src/shared/packages/pyforge-herald/tests/unit/test_claims.py`, `src/shared/packages/pyforge-herald/tests/unit/test_cli_notice_epic10.py`, `src/shared/packages/pyforge-herald/tests/unit/test_cli_progress.py`, `src/shared/packages/pyforge-herald/tests/unit/test_cli_success.py`, `src/shared/packages/pyforge-herald/tests/unit/test_deck_exports_handlers.py`, `src/shared/packages/pyforge-herald/tests/unit/test_deck_pipeline.py`, `src/shared/packages/pyforge-herald/tests/unit/test_local_ship.py`, `src/shared/packages/pyforge-herald/tests/unit/test_notices.py`, `src/shared/packages/pyforge-herald/tests/unit/test_webhook.py` |
| 55.1 | The dossier is rewritten from a fresh read of the source, to one outline, wit... | none observed |
| 56.1 | Herald's exit codes are held to their declared domain | `src/shared/packages/pyforge-herald/tests/meta/test_exit_codes_match_the_exit_declaration.py`, `src/shared/packages/pyforge-herald/tests/unit/test_auth.py` |
| 57.1 | Herald's verbs take both spellings for JSON | none observed |
| 58.1 | Herald's suite runs under xdist, its site builds in one worker | `src/shared/packages/pyforge-herald/tests/meta/test_site_builders_share_a_worker.py` |
| 59.1 | Herald's site builds run side by side, each worker in its own copy of docs-site | `src/shared/packages/pyforge-herald/tests/meta/test_agent_surface_and_changes.py`, `src/shared/packages/pyforge-herald/tests/meta/test_one_generator.py`, `src/shared/packages/pyforge-herald/tests/meta/test_site_builders_share_a_worker.py` |
| 60.1 | Herald's build groups hold only the builds their tests share | `src/shared/packages/pyforge-herald/tests/meta/test_agent_surface_and_changes.py`, `src/shared/packages/pyforge-herald/tests/meta/test_one_generator.py` |
| 61.1 | Herald's test builds keep the docs pages they already rendered | `src/shared/packages/pyforge-herald/tests/meta/test_agent_surface_and_changes.py`, `src/shared/packages/pyforge-herald/tests/unit/test_shelf_docs_loader_reuse.py` |
| 62.1 | Herald's two-builds test names what differs | `src/shared/packages/pyforge-herald/tests/meta/test_one_generator.py`, `src/shared/packages/pyforge-herald/tests/unit/test_pages_astro_differences_report.py` |
| 63.1 | Herald's site-shell group holds only its own build | `src/shared/packages/pyforge-herald/tests/meta/test_site_builders_share_a_worker.py`, `src/shared/packages/pyforge-herald/tests/meta/test_site_shell.py` |
| 64.1 | Herald's site builds write Pagefind's files whole under load | none observed |
| 65.1 | Herald's glossary names M3, the design twin, the dev overlay and the token st... | none observed |
| 66.1 | Herald's skill citations are checked at their lines | none observed |
| 67.1 | The Design-only files herald keeps land in the repository | none observed |
| 67.2 | Five decks retire to archive/presentations/ | none observed |
| 67.3 | The Design bridge retires with every consumer | none observed |
| 67.4 | A currency check judges each deck's structural drift from a clean clone | none observed |
| 67.5 | The refresh run re-derives every deck from hashed inputs after a hand merge | none observed |
| 67.6 | Each deck's facts record its station's roster, verbs and capabilities by marker | none observed |
| 67.7 | The standard states the present, tests hold it, and the Design-wrapped head r... | `src/shared/packages/pyforge-herald/tests/unit/test_deck_history.py` |
| 67.8 | The roadmap shows shipped capabilities by quarter and what is next, from repo... | none observed |
| 67.9 | Herald's docs pages state the present | none observed |
| 67.10 | The Atlas deck states the present | none observed |
| 67.11 | The Doctor deck states the present | none observed |
| 67.12 | The Genesis deck states the present | none observed |
| 67.13 | The Herald deck states the present | none observed |
| 67.14 | The Marshal deck states the present | none observed |
| 67.15 | The Mason deck states the present | none observed |
| 67.16 | The Scribe deck states the present | none observed |
| 67.17 | The Steward deck states the present | none observed |
| 67.18 | The Unifying Strategy deck states the present | none observed |
| 67.19 | The Warden deck states the present | none observed |
| 67.20 | The agentic-sdlc deck uses the fleet's current names | none observed |
| 68.1 | The posters are published and a weekly check keeps watch | none observed |
| 69.1 | herald deck history lists and writes every version of a deck's outputs | none observed |
| 69.2 | Each published infographic has a History page on the site | none observed |
| 70.1 | the ledger closes the rows the burn-down found done | none observed |
| 70.2 | the burn-down's quick fixes | none observed |
| 71.1 | the retired-transport test judges importable source, not leftover bytecode | `src/shared/packages/pyforge-herald/tests/unit/test_cli_deck_qa.py` |
| 72.1 | Herald's test builds copy a build already made from the same inputs | `src/shared/packages/pyforge-herald/tests/meta/test_agent_surface_and_changes.py`, `src/shared/packages/pyforge-herald/tests/meta/test_build_cache.py`, `src/shared/packages/pyforge-herald/tests/meta/test_one_generator.py` |
| 73.1 | Herald's tests start node with a compile cache | `src/shared/packages/pyforge-herald/tests/meta/test_build_temp_root.py`, `src/shared/packages/pyforge-herald/tests/meta/test_node_compile_cache.py` |
| 74.1 | the roadmap is counted from the ticket tree | `src/shared/packages/pyforge-herald/tests/meta/test_no_store_path_literals.py`, `src/shared/packages/pyforge-herald/tests/meta/test_roadmap.py` |
| 74.2 | the dossier's figures and the fleet board count the ticket tree's statuses | `src/shared/packages/pyforge-herald/tests/meta/test_dossier_cutover_claims.py`, `src/shared/packages/pyforge-herald/tests/meta/test_no_store_path_literals.py`, `src/shared/packages/pyforge-herald/tests/meta/test_one_generator.py`, `src/shared/packages/pyforge-herald/tests/meta/test_site_shell.py`, `src/shared/packages/pyforge-herald/tests/unit/test_dossier_structure.py`, `src/shared/packages/pyforge-herald/tests/unit/test_status_pages_flag_states.py`, `src/shared/packages/pyforge-herald/tests/unit/test_verify_claims_emit.py` |
| 74.3 | deck facts are derived from the ticket tree | `src/shared/packages/pyforge-herald/tests/meta/test_no_store_path_literals.py` |
| 74.4 | the currency check judges decks against the ticket tree | `src/shared/packages/pyforge-herald/tests/meta/test_no_store_path_literals.py`, `src/shared/packages/pyforge-herald/tests/unit/test_deck_history.py` |
| 74.5 | herald's contract test, docs sources, skill and persona follow the store and ... | `src/shared/packages/pyforge-herald/tests/meta/test_agent_surface_and_changes.py`, `src/shared/packages/pyforge-herald/tests/meta/test_public_contract.py`, `src/shared/packages/pyforge-herald/tests/meta/test_release_comms_routing.py`, `src/shared/packages/pyforge-herald/tests/meta/test_skf_skill_and_persona.py`, `src/shared/packages/pyforge-herald/tests/meta/test_slides_generator_routing.py`, `src/shared/packages/pyforge-herald/tests/unit/test_deck_history.py`, `src/shared/packages/pyforge-herald/tests/unit/test_dossier_structure.py`, `src/shared/packages/pyforge-herald/tests/unit/test_tests_name_no_retired_path.py` |
| 74.6 | the dossier, the decks and herald's docs pages state the v7 present | `src/shared/packages/pyforge-herald/tests/meta/test_v7_present_wording.py` |
| 74.7 | Herald's compiled skill passes skill-check: its body fits 500 lines and the d... | `src/shared/packages/pyforge-herald/tests/meta/test_skf_skill_and_persona.py` |
| 75.1 | the requirement lines of herald's initiative pass spec_lint.py | none observed |
| 75.2 | herald's plans and entries pass tickets.py trace | none observed |
| 75.3 | herald's open deferral rows from the move's Epic are triaged | `src/shared/packages/pyforge-herald/tests/meta/test_no_store_path_literals.py`, `src/shared/packages/pyforge-herald/tests/meta/test_roadmap.py`, `src/shared/packages/pyforge-herald/tests/meta/test_skf_skill_and_persona.py` |
| 76.1 | the facts ledger counts the pyforge-pipeline-workbench unit's own lines and e... | none observed |
| 76.2 | a deck tells what the product is and that nothing of it is built yet | none observed |
| 76.3 | a poster carries the product's whole subject, and a slide deck is derived fro... | none observed |
| 76.4 | an executive summary and the export set carry the product's own figures | none observed |
| 76.5 | two docs pages and a dossier entry explain the product and its plan | none observed |
| 77.1 | a status change commits no generated page | none observed |
| 77.2 | dossier facts and live tests follow the derived pages | none observed |
| 77.3 | deck facts are derived once per test run | none observed |

## Quality Gates

| Gate | Target | Enforcement |
|------|--------|-------------|
| Unit coverage | ≥80% | Story 19.3 CI gate |
| Integration coverage | ≥70% | Story 19.3 CI gate |
| Forbidden placeholder token | zero occurrences | this generator (hard fail) |
| Idempotent regen | byte-identical on unchanged tree | FR-132 |
| Story-id coverage drift | every ticket of the initiative in matrix | `--check` (CAP-5 / Story 19.4) |

## Regeneration

```bash
python scripts/bmad_tea_playwright.py --project pyforge-herald
python scripts/bmad_tea_playwright.py --all
python scripts/bmad_tea_playwright.py --project pyforge-herald --check
python scripts/bmad_tea_playwright.py --all --check
```

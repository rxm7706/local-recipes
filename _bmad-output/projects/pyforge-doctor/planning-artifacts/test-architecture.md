---
title: "Test Architecture — pyforge-doctor"
type: test-architecture
generator: bmad_tea_playwright.py
generator_version: 2.1.0
status: generated
station: doctor
source_fingerprint: 9dfbc30fc765464c
story_count: 223
test_file_count: 139
coverage_target_unit: ">=80%"
coverage_target_integration: ">=70%"
---

# Test Architecture — PyForge Doctor

This document is **machine-generated** by `bmad_tea_playwright.py` (v2.1.0). Do not hand-edit; re-run the generator after epics or tests change.

## Executive Summary

- **Station:** `pyforge-doctor`
- **Stories parsed:** 223
- **Epics parsed:** 81
- **Test files inventoried:** 139 under `src/shared/packages/pyforge-doctor/tests/`
- **Frameworks:** pytest (unit/integration/meta) + Playwright where present
- **Coverage targets:** unit ≥80%, integration ≥70% (gated by Story 19.3)
- **Source fingerprint:** `9dfbc30fc765464c`

## Risk Assessment

### High-risk epics

- Epic 1: Pre-flight Check (walking skeleton)
- Epic 11: Tracked deferred-work entries get periodically re-verified against live code
- Epic 59: Every registered page is read, and the documentation currency checks fail (spec-pyforge-doctor CAP-84)
- Epic 77: A resolved row carries its proof, and its fix survives the branch (spec-pyforge-doctor CAP-29 amended; CAP-102)

### Medium-risk epics

- Epic 2: Fleet Pulse (doctor monitor --fleet)
- Epic 3: Diagnose & Prescribe (doctor diagnose --prescribe)
- Epic 4: The frontier, decomposed (v1.x — added 2026-08-02)
- Epic 7: Deferred-work visibility
- Epic 8: The legacy deferred-work backlog comes home
- Epic 9: The hygiene sweep generalizes, and staleness surfaces itself
- Epic 13: Backlog-intake surfaces deferred entries during story drafting
- Epic 14: The bmad-suite's lag is as visible as the core's
- Epic 15: The suite pipeline's drift is ambient at every stage
- Epic 16: Sibling dreams directories don't drift silently
- Epic 17: Gather/prescribe hook spec
- Epic 19: Suite drift matches the channel catalog (registry-aware upstream)
- Epic 24: The coverage gate ships outside every station it judges (spec-coverage-gate-independence CAP-1..3)
- Epic 25: One chain per station — the sprawl gate, the FR check, and a ledger that survives a rebase (spec-one-chain-per-station CAP-2, CAP-5, CAP-3(g))
- Epic 30: The documentation is right, and refreshing it is repeatable (spec-pyforge-doctor CAP-83, CAP-84)
- Epic 32: The coverage gate diffs against the remote-tracking ref (spec-coverage-gate-independence CAP-4)
- Epic 34: Every capability ships behind a flag — the rule, the gate outside every station, and the retrofit inventory (spec-feature-flag-governance CAP-1, CAP-2, CAP-7; CAP-4's gate clause)
- Epic 36: A fold is proven complete before its file moves, and the sibling check follows the archive (spec-one-chain-per-station CAP-11)
- Epic 41: Phases 4 and 5 of the deferral burn-down: doctor's medium and low deferrals
- Epic 67: The contract mutation tests analyse each module once (spec-pyforge-steward:CAP-175)
- Epic 68: Capability-effect runs a project's git greps side by side (spec-pyforge-steward:CAP-175)
- Epic 69: The chain-currency sweep scans the fleet once (spec-pyforge-steward:CAP-175)
- Epic 70: The flag scripts read each story spec once and each path without walking its parents (spec-pyforge-steward:CAP-175)
- Epic 76: The deferral burn-down closes what is done and fixes what is small

### Low-risk epics

- Epic 5: The verdict on the Marshal's own row
- Epic 6: Every verdict comes home (Charter §6, generalized)
- Epic 10: Doctor notices when BMAD-METHOD's own installed core falls behind upstream
- Epic 12: The fleet's own hygiene/verification tooling gets its documented sharp edges fixed
- Epic 18: Doctor owns its skill, persona, and one portal job
- Epic 20: Doctor reads the whole suite and guards the estate's two blind spots
- Epic 21: Realization-gate hygiene (fleet readiness 2026-09-09)
- Epic 22: General documentation stops contradicting itself, and stays that way (spec-general-docs-consistency CAP-1..6)
- Epic 23: Leftover docs fold into Diátaxis (spec-docs-shelf-alignment CAP-1..7)
- Epic 26: The map of what no agent can verify without a live proof (spec-pyforge-doctor CAP-77)
- Epic 27: A PR is judged at its merge-base, and a merge subject names its station (spec-pyforge-doctor CAP-78)
- Epic 28: A frontmatter reader that stops at the fence, not at the first dashes (spec-pyforge-doctor CAP-81)
- Epic 29: The sibling drift check records a human acknowledgement and knows where the sibling went (spec-pyforge-doctor CAP-82)
- Epic 31: Doctor names the refs it judges by their full refname (spec-pyforge-doctor CAP-85)
- Epic 33: A recommended follow-up review is carried, checked on every PR (spec-pyforge-doctor CAP-86)
- Epic 35: Capability-ledger's post-PIN check reads only live Specs (spec-pyforge-doctor CAP-87)
- Epic 37: The legacy intake-spec tier retires, and the intake inbox keeps only its README (spec-one-chain-per-station CAP-11)
- Epic 38: Doctor stops letting deferrals and dead checks pile up (spec-pyforge-doctor CAP-29, CAP-88, CAP-42, CAP-1)
- Epic 39: `pr-preflight` runs every step of the Detectors scripts lane (spec-pyforge-doctor CAP-42, CAP-43)
- Epic 40: Phase 2 of the deferral burn-down: doctor's high deferrals
- Epic 42: A repeated frontmatter key in a story spec turns Detectors red (spec-pyforge-doctor CAP-81, CAP-86)
- Epic 43: bmad-drift knows the files marshal dispatch writes into Tier-3 (spec-pyforge-doctor CAP-11, CAP-12)
- Epic 44: The doctor check speed budget holds under preflight load (spec-pyforge-doctor CAP-1, NFR-4)
- Epic 45: Doctor names the CI surfaces that drifted, stuck or outlived their review date (spec-pyforge-doctor CAP-89)
- Epic 46: The env-hygiene scan stops growing with the test suite (spec-pyforge-doctor CAP-1, NFR-4)
- Epic 47: The Detectors scripts lane finishes inside its timeout (spec-pyforge-doctor CAP-42, CAP-43)
- Epic 48: One registry orders the whole Pages site, and a stale site tells on itself (spec-pyforge-doctor CAP-90, CAP-91)
- Epic 49: The detector registry finds each detector's task by its path (spec-pyforge-doctor FR-15)
- Epic 50: Every requirement arrow resolves to a defined capability (spec-pyforge-doctor CAP-92, CAP-93; FR-14..FR-16)
- Epic 51: The flag inventory and the gate measure the CAP-7 retrofit as ruled (a fix under spec-pyforge-doctor CAP-20; the Guild flag rule's rulings R4, R6, R8 of 2026-10-26)
- Epic 53: The archived doctor Dreams live in one archive home (spec-one-chain-per-station:CAP-11)
- Epic 54: The absorbed doctor Spec folders live in one archive home (spec-one-chain-per-station:CAP-11)
- Epic 55: The repo-scope detectors and the doctor suite answer in seconds (fixes under spec-pyforge-doctor CAP-20 and CAP-42; relay of spec-pyforge-steward:CAP-175)
- Epic 56: The cutover's detectors read the real ledger and the writer lock, and a source that measured nothing is never a pass (spec-pyforge-doctor CAP-93, CAP-94, CAP-95, CAP-100)
- Epic 57: The doctor Spec says what the code does, and its public contract is written once (spec-pyforge-doctor CAP-96..CAP-99; decisions D1 and D4)
- Epic 58: The package-local half is the rebuild oracle, and the branch's baselines name only live Specs (spec-pyforge-doctor CAP-97, CAP-59)
- Epic 60: The documentation refresh's deferred rows close (spec-pyforge-doctor CAP-84, CAP-2, CAP-3)
- Epic 61: The documentation says what the tree does (spec-pyforge-doctor CAP-84)
- Epic 62: The kill switch writes the flag tree whole and reports its reason (spec-pyforge-doctor CAP-96)
- Epic 63: Doctor's verdict takes its exit codes from the declaration (spec-pyforge-steward:CAP-184)
- Epic 64: A tag of another spine is written qualified (spec-one-chain-per-station:CAP-9)
- Epic 65: Doctor's verbs take both spellings for JSON (spec-pyforge-steward:CAP-185)
- Epic 66: The detector run measures the doctor sources beside the script detectors (spec-pyforge-steward:CAP-175)
- Epic 71: The live writer-lock proof runs on a dispatched branch run (spec-pyforge-doctor CAP-100)
- Epic 72: The sample's skill-description finding reaches doctor (no capability text moves)
- Epic 73: Doctor's skill citations are checked at their lines (no capability text moves)
- Epic 74: Doctor judges whether herald's outputs are current (spec-pyforge-doctor CAP-101; CAP-84 amended)
- Epic 75: Doctor warns once per drifted deck (spec-pyforge-doctor CAP-101 amended)
- Epic 79: The skills catalog reads only the skill directories git keeps (spec-pyforge-doctor CAP-84)
- Epic 80: Capability-effect greps only the Python files it counts (spec-pyforge-doctor CAP-17)
- Epic 81: The review's findings on Stories 79.1 and 80.1 are fixed (spec-pyforge-doctor CAP-84 and CAP-17)
- Epic 78: The Cursor pilot's audit closes doctor's four gate gaps (spec-pyforge-doctor CAP-29 and CAP-102 amended; CAP-103)
- Epic 82: The drift check classifies an attended-smoke record (spec-pyforge-doctor CAP-11 and CAP-12; no capability text moves)

## Test Inventory

| Relative path | Level | Linked stories |
|---------------|-------|----------------|
| `src/shared/packages/pyforge-doctor/tests/meta/test_atlas_sole_mcp_import.py` | meta | none observed |
| `src/shared/packages/pyforge-doctor/tests/meta/test_bmad_drift_tier3_marshal_shapes.py` | meta | none observed |
| `src/shared/packages/pyforge-doctor/tests/meta/test_cli_bridge_sole_subprocess.py` | meta | none observed |
| `src/shared/packages/pyforge-doctor/tests/meta/test_coverage_gate_stays_outside_every_station.py` | meta | none observed |
| `src/shared/packages/pyforge-doctor/tests/meta/test_docs_currency_generator_trust.py` | meta | none observed |
| `src/shared/packages/pyforge-doctor/tests/meta/test_env_hygiene_no_execution.py` | meta | none observed |
| `src/shared/packages/pyforge-doctor/tests/meta/test_epics_status_tracks_the_ledger.py` | meta | none observed |
| `src/shared/packages/pyforge-doctor/tests/meta/test_flag_gate_stays_outside_every_station.py` | meta | none observed |
| `src/shared/packages/pyforge-doctor/tests/meta/test_hatchling_floor_agrees.py` | meta | none observed |
| `src/shared/packages/pyforge-doctor/tests/meta/test_no_warden_import.py` | meta | none observed |
| `src/shared/packages/pyforge-doctor/tests/meta/test_package_half_is_the_oracle.py` | meta | none observed |
| `src/shared/packages/pyforge-doctor/tests/meta/test_portal_fleet_pulse.py` | meta | none observed |
| `src/shared/packages/pyforge-doctor/tests/meta/test_preflight_mirrors_scripts_suite.py` | meta | none observed |
| `src/shared/packages/pyforge-doctor/tests/meta/test_prescribe_pure_function.py` | meta | none observed |
| `src/shared/packages/pyforge-doctor/tests/meta/test_public_contract.py` | meta | none observed |
| `src/shared/packages/pyforge-doctor/tests/meta/test_read_only_guard.py` | meta | none observed |
| `src/shared/packages/pyforge-doctor/tests/meta/test_refs_are_full_refnames.py` | meta | none observed |
| `src/shared/packages/pyforge-doctor/tests/meta/test_score_pure_function.py` | meta | none observed |
| `src/shared/packages/pyforge-doctor/tests/meta/test_skf_domain_skill.py` | meta | none observed |
| `src/shared/packages/pyforge-doctor/tests/meta/test_source_independence.py` | meta | none observed |
| `src/shared/packages/pyforge-doctor/tests/meta/test_sources_warden_no_subprocess.py` | meta | none observed |
| `src/shared/packages/pyforge-doctor/tests/meta/test_station_persona.py` | meta | none observed |
| `src/shared/packages/pyforge-doctor/tests/meta/test_verdict_narrows_warden.py` | meta | none observed |
| `src/shared/packages/pyforge-doctor/tests/meta/test_verdict_reads_the_exit_declaration.py` | meta | none observed |
| `src/shared/packages/pyforge-doctor/tests/meta/test_verdict_sole_ownership.py` | meta | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_capability_ledger.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_check_speed_budget.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_checks_env_hygiene.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_checks_registry.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_cli_backlog_intake.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_cli_bridge.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_cli_check.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_cli_diagnose.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_cli_monitor.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_detector_incident_log.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_feed_status.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_flag_kill_switch.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_fleet_scan_currency_feeds.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_fleet_scan_pitch_roster.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_fleet_surface.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_hooks_plugins.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_hygiene_definitions.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_landing_evidence_conformance.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_live_capability_ledger_case_list.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_live_checks_env_hygiene.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_live_cutover_ledger.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_live_flag_kill_switch.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_live_hygiene_definitions.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_bmad_method.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_board.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_board_chain_layers_audit.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_capability_effect_caller_reach.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_chain_deferred_work.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_chain_dreams_hygiene.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_chain_due_for_verification.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_chain_source_spec_resolution.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_chain_spec_surface.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_ci_pause_drift.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_docs_shelf.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_factory.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_general_docs_consistency.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_hygiene.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_live_proof_surfaces.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_one_chain.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_one_chain_fold_complete.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_one_chain_fr_arrows.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_pages_liveness.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_status_body_consistency.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_status_body_open_questions.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_status_body_promissory.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_status_body_status_comment.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_main_stub.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_models.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_prescribe_partition.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_prescribe_rank.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_prescribe_root_cause.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_prescribe_safe_upgrade.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_refs_full_refnames.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_score.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_atlas.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_atlas_watch_axes.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_backlog_intake.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_bmad_config.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_bmad_method.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_board.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_board_chain_completeness.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_board_chain_layers_audit.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_board_check_layout.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_board_dashboard_drift.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_burn_down_audit.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_burn_down_audit_detectors_row.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_capability_effect_caller_reach.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_capability_effect_verified.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_deferred_work.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_dream_chain.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_dreams_hygiene.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_due_for_verification.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_frontmatter_parse.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_source_spec_resolution.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_spec_surface.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_ci_pause_drift.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_deck_currency.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_deps_forward_dependency.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_dispatch.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_docs_currency.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_docs_map_hygiene.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_docs_shelf.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_factory.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_frontmatter_duplicate_keys.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_frozen_path.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_general_docs_consistency.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_honest_reads_41_2.py` | unit | 41.2 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_hunk_survival.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_hunk_survival_citations.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_hunk_survival_counts.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_hygiene.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_ledger.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_ledger_direction.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_live_proof_surfaces.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_marshal_story_status.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_marshal_story_status_loop_home.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_one_chain.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_one_chain_fold_complete.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_one_chain_fr_arrows.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_pages_liveness.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_pixi_currency.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_platform_policy.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_registry.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_sibling_dreams.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_status_body_consistency.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_status_body_open_questions.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_status_body_promissory.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_status_body_status_comment.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_unmeasured.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_warden.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_writer_lock.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_testing_kit_import.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_verdict.py` | unit | none observed |

## Story Coverage Matrix

| Story | Title | Linked test files |
|-------|-------|-------------------|
| 1.1 | Package scaffold, frozen Finding/DoctorReport contract & exit-code module | none observed |
| 1.2 | Wrap warden's engine-availability self-check (FR-1) | none observed |
| 1.3 | Tri-state, individually addressable checks (FR-2) | none observed |
| 1.4 | Credential/environment-hygiene check (FR-3) | none observed |
| 1.5 | `doctor check` CLI wiring, `--json`, and the speed budget (FR-9, NFR-4) | none observed |
| 2.1 | Atlas gather filter — staleness axis, MCP-first with CLI fallback (FR-5, AD-6) | none observed |
| 2.2 | cve and abandonment watch axes (FR-4) | none observed |
| 2.3 | `doctor monitor --fleet` CLI wiring, default axis set, `--json` (FR-9) | none observed |
| 3.1 | Partition findings by actionability (FR-6, AD-4) | none observed |
| 3.2 | Rank the actionable partition (FR-7, AD-4) | none observed |
| 3.3 | Root-cause naming (FR-8) | none observed |
| 3.4 | `doctor diagnose --target … --prescribe` CLI wiring, `--json` (FR-9) | none observed |
| 4.1 | Health scoring (FR-10) | none observed |
| 4.2 | Persistent fleet-health surface (FR-11) | none observed |
| 4.3 | Adoption-tracking watch axis (FR-12) | none observed |
| 4.4 | Safe upgrade-path recommendation (FR-13) | none observed |
| 5.1 | Marshal-durability source, independent by construction | none observed |
| 5.2 | Render the verdict through a `doctor` verb | none observed |
| 6.1 | Profile `doctor check` and bring it inside its budget | none observed |
| 6.2 | A source registry Doctor owns | none observed |
| 6.3 | The repo/runtime split survives the move | none observed |
| 6.4 | The ledger verdicts come home | none observed |
| 6.5 | The board verdicts come home | none observed |
| 6.6 | The chain verdicts come home | none observed |
| 6.7 | `forward_dependency` comes home, and the harness coupling is decided | none observed |
| 6.8 | `bmad_drift` comes home without breaking the board | none observed |
| 6.9 | The `scripts/` shims retire | none observed |
| 6.10 | Independence is structural, for every source | none observed |
| 6.11 | The classifier recognizes a spike report *(added 2026-08-11 — FR-16)* | none observed |
| 6.12 | bmad-drift counts every pixi environment, table-form ones too | none observed |
| 6.13 | The spec-to-PRD currency edge ignores a landing's memlog bookkeeping | none observed |
| 7.1 | The emitter mints identity at defer time | none observed |
| 7.2 | Grandfather the 470 at a dated cut-off | none observed |
| 7.3 | The detector sees anonymous Tier-3 entries | none observed |
| 7.4 | One severity, both sides | none observed |
| 8.1 | The parser reads every legacy Tier-3 shape | none observed |
| 8.2 | Minting picks the next free suffix per station convention | none observed |
| 8.3 | The fix mode promotes the backlog and refuses on collision | none observed |
| 8.4 | The baseline re-stamps so a second run is a no-op | none observed |
| 8.5 | The detector recognizes content that already reached the ledger by another path | none observed |
| 8.6 | DW-FU-8-4 closes — the collision-abort redesign, plus the parsing gap it surf... | none observed |
| 8.7 | The promoter learns to copy already-identified-but-untracked entries too | none observed |
| 9.1 | The five hygiene finding classes get testable definitions | none observed |
| 9.2 | The sweep runs against all eight stations | none observed |
| 9.3 | Hygiene findings report and never mutate | none observed |
| 9.4 | Loop-home staleness surfaces in the ATTENTION block | none observed |
| 10.1 | The declared floor and the installed core are compared and reported | none observed |
| 10.2 | The installed core is compared against the latest upstream release | none observed |
| 10.3 | The drift surfaces ambiently, never gates | none observed |
| 11.1 | Due-for-verification entries are selected, per project | none observed |
| 11.2 | Churn-based cost filtering skips entries whose code has not moved | none observed |
| 11.3 | Mechanically-checkable claims are verified without an agent | none observed |
| 11.4 | Judgment-requiring entries get an evidence-grounded verdict | none observed |
| 11.5 | Verification reaches across project boundaries | none observed |
| 11.6 | Near-duplicate entries surface as one defect class | none observed |
| 11.7 | Verification staleness surfaces in the ambient fleet report | none observed |
| 12.1 | The hygiene/verification catalog stays a maintained, current artifact | none observed |
| 12.2 | The exemplar standard conformance table is refreshed and re-verified | none observed |
| 12.3 | Chain completeness parses capability ids, not a bare substring match | none observed |
| 12.4 | Dream chain gap count surfaces in the ambient ATTENTION block | none observed |
| 12.5 | The spec surface baseline write race is closed | none observed |
| 13.1 | A drafting session surfaces matching deferred-work entries for an epic | none observed |
| 14.1 | The bmad-suite is compared against upstream, derived not declared | none observed |
| 15.1 | GitHub releases unblind the npm-invisible packages | none observed |
| 15.2 | Channel and recipe staleness are ambient findings | none observed |
| 16.1 | The shared-title diff is an ambient finding | none observed |
| 17.1 | Extract gather/prescribe source plugins | none observed |
| 18.1 | SKF domain skill and BMAD persona for doctor | none observed |
| 18.2 | First portal slice — last fleet pulse | none observed |
| 19.1 | The suite watched set matches the channel catalog and upstream follows recipe... | none observed |
| 20.1 | Suite drift maps every active member, derived from the roster | none observed |
| 20.2 | The render-HALT class has a detector | none observed |
| 20.3 | `frozen-path-changed` exists | none observed |
| 20.4 | `bmad-os-root-cause-analysis` is doctor-wielded | none observed |
| 20.5 | The version-drift Spec's open questions are written back | none observed |
| 21.1 | `DEFERRED_SPECS` stops reading as a live exemption when it is not one | none observed |
| 21.2 | A Spec with no `status:` line is a finding, not a silent exemption | none observed |
| 21.3 | `sibling-dreams-drift` joins on the key the two trees actually share | none observed |
| 21.4 | `CONSTITUTIVE` is derived from the roster, not hardcoded beside it | none observed |
| 21.5 | The deferred-work verifier resolves a project-relative `source_spec` from the... | none observed |
| 21.6 | `dreams-hygiene` reconciles every Dream file, and README:71 is enforced | none observed |
| 21.7 | The pixi candidate ledgers get their staleness check | none observed |
| 21.8 | Deferred-work intake refuses an entry that cites nothing checkable | none observed |
| 21.9 | A capability with no caller outside its own tests is a finding | none observed |
| 21.10 | A `verified:` line on a capability is read and rendered | none observed |
| 21.11 | The effect check renders beside `story-status-check` | none observed |
| 21.12 | A body that says "3 of 9" under `realized` is a finding | none observed |
| 21.13 | `open_questions: []` over a live memlog question is a finding | none observed |
| 21.14 | Promissory language under a terminal status is measured before it ships | none observed |
| 21.15 | A status comment that contradicts its own ledger is a finding | none observed |
| 21.16 | The status/body check renders where the operator already looks | none observed |
| 22.1 | The 2 identity contradictions are fixed at their source | none observed |
| 22.2 | The 4 cross-cutting decay findings are corrected | none observed |
| 22.3 | A repeatable Doctor detector catches this class of drift going forward | none observed |
| 22.4 | A Diátaxis-adapted information architecture is designed for the general-facin... | none observed |
| 22.5 | The Tutorials/Getting-Started and How-to-Guides quadrants are populated | none observed |
| 22.6 | README.md, CLAUDE.md, and AGENTS.md point cleanly into the reorganized structure | none observed |
| 23.1 | Entry points are indexes; one owner per fact | none observed |
| 23.2 | Fold the getting-started and air-gap cluster; stub the binders | none observed |
| 23.3 | Sunset docs/specs/ by frontmatter status | none observed |
| 23.4 | Empty the intake inbox per its own README | none observed |
| 23.5 | Archive citations for the five already-moved _bmad-output/ files | none observed |
| 23.6 | MAP names publish roots; do not mint an empty vizro/ tree | none observed |
| 23.7 | A new Doctor source flags leftover-shelf occupancy | none observed |
| 24.1 | The evaluator and the thresholds move out of marshal's package, together | none observed |
| 24.2 | An import-linter contract catches the class structurally | none observed |
| 24.3 | The surfaces are reconciled so no file is governed twice or not at all | none observed |
| 25.1 | A new Dream or Spec folder without a declared exemption is a finding | none observed |
| 25.2 | A product requirement minted after the rule date names its source capability | none observed |
| 25.3 | The ledger-regression verdict reads a re-key map, so a rebase moves done rows... | none observed |
| 26.1 | A touched live-proof-only surface gets an advisory Doctor finding naming it | none observed |
| 27.1 | A PR is judged at its merge-base, and a merge subject names its station | none observed |
| 27.2 | `ledger-direction` reads the station's rekey map | none observed |
| 27.3 | A station's legacy-template history stays attributed after its template changes | none observed |
| 27.5 | A bare-form merge is attributed by the paths its diff touches | none observed |
| 27.6 | A rekey map translates only the merges that came before it | none observed |
| 28.1 | A frontmatter reader that stops at the fence, not at the first dashes | none observed |
| 29.1 | A per-Dream acknowledgement silences exactly one sibling hash, and the siblin... | none observed |
| 30.1 | The map is enforced within its scope, the stubs are gone, and the new pages a... | none observed |
| 30.2 | docs/map.yaml is the registry, MAP.md is its render, and `docs-currency` reds... | none observed |
| 30.3 | The reference pages are generated — pixi tasks, station CLIs, detectors, skil... | none observed |
| 30.4 | The docs, Dream and planning warn backlog is cleared | none observed |
| 30.5 | docs-currency tells a generator that cannot run from a stale page, and stops ... | none observed |
| 31.1 | Every Doctor source names the branch it reads by its full refname | none observed |
| 32.1 | The gate's base normalizer names the remote-tracking ref | none observed |
| 33.1 | The deferred-work source reds a done story whose recommended follow-up review... | none observed |
| 34.1 | The flag rule has a closed exemption list, a rule-date baseline and one block... | none observed |
| 34.2 | The flag gate ships in scripts, outside every station, and runs in detectors-ci | none observed |
| 34.3 | The flag gate reads the tree metadata — per-environment defaults and the 90-d... | none observed |
| 34.4 | Each station has a checked-in flag inventory of its runtime capabilities | none observed |
| 34.5 | The flag gate reds a landed flagged story whose test does not run both states | none observed |
| 34.6 | A flag key shared by several done stories is judged against the latest one | none observed |
| 34.7 | A retired flag leaves the tree only by its owner, and never while read | none observed |
| 35.1 | capability-ledger's post-PIN check reads only live Specs | none observed |
| 36.1 | A fold-complete check proves each archived Dream's body is in its station Dream | none observed |
| 36.2 | The sibling-drift check reads acknowledged Dreams under the archive | none observed |
| 37.1 | docs/specs and docs/intake empty, and the legacy tier's index and check retire | none observed |
| 38.1 | A `verified:` line written from now on cites what it read | none observed |
| 38.2 | `spec-surface` names a Spec surface glob that matches nothing | none observed |
| 38.3 | The fleet hygiene sweep runs with the other detectors, warn-only | none observed |
| 38.4 | `doctor check .` completes on the primary checkout | none observed |
| 38.5 | The detector-aggregate tests run where Doctor's run-deps are installed | none observed |
| 39.1 | `pr-preflight` runs the detector-aggregate tests where Doctor's run-deps are ... | none observed |
| 40.1 | Doctor executes no code from the judged tree, and an unresolved head or a fai... | none observed |
| 40.2 | docs-currency runs Doctor's own generator against the judged tree, never the ... | none observed |
| 41.1 | The chain sources measure what they claim: spec-surface, dream-chain, the def... | none observed |
| 41.2 | The ledger, story-status and capability-effect sources degrade honestly, the ... | `src/shared/packages/pyforge-doctor/tests/unit/test_sources_honest_reads_41_2.py` |
| 41.3 | The board, factory, hygiene and status-body sources read frontmatter one way,... | none observed |
| 41.4 | The check CLI, the env and engines checks, the score and the bmad-method sour... | none observed |
| 41.5 | A new story reopens its done epic without reading as a ledger regression | none observed |
| 41.6 | Chain-completeness counts the one-chain fold's citation window again | none observed |
| 42.1 | A repeated frontmatter key in a story spec turns Detectors red | none observed |
| 43.1 | bmad-drift knows every file marshal dispatch writes into Tier-3 | none observed |
| 44.1 | The doctor check speed budget is judged on the CPU the check spends | none observed |
| 45.1 | Doctor names every CI surface that drifted, stuck or outlived its review date | none observed |
| 45.3 | The fleet-picture meta-test names every probe `main()` calls | none observed |
| 45.4 | The ci-pause relay keeps steward's reason | none observed |
| 46.1 | The env-hygiene scan walks each tree once and skips test code | none observed |
| 47.1 | The aggregate scripts test checks scope filtering without gathering | none observed |
| 48.1 | One registry orders every section of the Pages site | none observed |
| 48.2 | A Pages deploy more than a day behind its inputs is named in fleet-picture | none observed |
| 48.3 | pages-liveness reads its published inputs from pages.yml | none observed |
| 49.1 | A detector's task is the one that runs its script | none observed |
| 50.1 | fr-without-cap resolves every arrow against a defined capability and names a ... | none observed |
| 50.2 | fr-baseline.json grows only through its script | none observed |
| 51.1 | the flag inventory and the gate measure the retrofit as ruled | none observed |
| 53.1 | Doctor's fourteen archived Dreams leave the live tree, and a Kinship wikilink... | none observed |
| 54.1 | Doctor's absorbed Spec folders move to the archive home | none observed |
| 55.1 | The hygiene source asks git grep twice, not twice per candidate | none observed |
| 55.2 | The chain-currency sweep audits the eight stations in one process | none observed |
| 55.3 | The doctor suite takes its worker count from the caller, not its own cmd | none observed |
| 55.4 | Doctor's live-tree readers run as their own half | none observed |
| 56.1 | frozen-path-changed reads the ledger's rebuilding rows, not a manifest that n... | none observed |
| 56.2 | capability-ledger judges every v1 row by its Spec heading, its mode and its e... | none observed |
| 56.3 | The aggregate reads a source that measured nothing as unmeasured, never pass | none observed |
| 56.4 | A source that finds no subject says so, in one cannot-evaluate warning | none observed |
| 56.5 | A chain write on a checkout that is not the writer is a named finding | none observed |
| 57.1 | The doctor Spec's markers and text say what the code does | none observed |
| 57.2 | Doctor's public contract is one companion file, and a meta-test reds what it ... | none observed |
| 57.3 | Doctor's chain closes: the oracle meta-test, the live ledger proof, the new c... | none observed |
| 58.1 | The chain, ledger, board and one-chain tests that build their own tree run in... | none observed |
| 58.2 | The docs, factory, method, env-hygiene and Pages tests that build their own t... | none observed |
| 58.3 | spec_surface_check.py prunes the baseline keys of Specs that no longer exist,... | none observed |
| 58.4 | The branch's baselines and governance reports are refreshed once, after every... | none observed |
| 59.1 | Every generated page is regenerated from a clean tree, and the workflow inven... | none observed |
| 59.2 | The stale authored pages are re-read against the sources that moved | none observed |
| 59.3 | Every unstamped authored page is verified and stamped | none observed |
| 59.4 | The package-level pages fold into the four quadrants | none observed |
| 59.5 | Atlas, doctor, warden and the steward operator duties each have a how-to | none observed |
| 59.6 | The front doors describe the tree as it is | none observed |
| 59.7 | docs-currency fails a page that is unstamped, stale or dead-referenced | none observed |
| 59.8 | The registry, the baselines and the chain close once, after every unit's last... | none observed |
| 60.1 | doctor monitor, diagnose and check say only what is true | none observed |
| 60.2 | docs-currency measures before it trusts git, and the generators stamp what th... | none observed |
| 60.3 | The shelf follows its own style guide, and the manticore and antigravity page... | none observed |
| 60.4 | Doctor's chain closes: CAP-84 reads shipped and the incident log's home is se... | none observed |
| 61.1 | The shelf, the front doors and the dossier say what the tree does | none observed |
| 62.1 | The kill switch writes the flag tree whole and reports its reason | none observed |
| 63.1 | Doctor's verdict takes its exit codes from the declaration | none observed |
| 64.1 | Doctor's source cites marshal's and the cutover's decisions qualified | none observed |
| 65.1 | Doctor's verbs take both spellings for JSON | none observed |
| 66.1 | The detector run measures the doctor sources beside the script detectors | none observed |
| 67.1 | The contract mutation tests analyse each module once | none observed |
| 68.1 | Capability-effect runs a project's git greps side by side | none observed |
| 69.1 | The chain-currency sweep scans the fleet once | none observed |
| 70.1 | The flag scripts read each story spec once and each path without walking its ... | none observed |
| 71.1 | The live writer-lock proof runs on a dispatched branch run | none observed |
| 72.1 | Doctor's skill description says the persona consults it | none observed |
| 73.1 | Doctor's skill citations are checked at their lines | none observed |
| 74.1 | Doctor judges whether herald outputs are current and names drift in fleet-pic... | none observed |
| 74.2 | docs-currency covers the herald pages and the roadmap, and the Design-bridge ... | none observed |
| 75.1 | Doctor warns once per drifted deck | none observed |
| 76.1 | the ledger closes the rows the burn-down found done | none observed |
| 76.2 | the burn-down's quick fixes | none observed |
| 77.1 | deferred-work-check holds a resolution line to the evidence its verdict needs | none observed |
| 77.2 | a resolved row's fix survives the branch and a test-only row touches only tests | none observed |
| 78.1 | a resolution line a branch writes cites only what exists | none observed |
| 78.2 | hunk survival counts a repeated line and fails closed in CI | none observed |
| 78.3 | a burn-down story cannot read done with an empty audit | none observed |
| 79.1 | The skills catalog reads only the skill directories git keeps | none observed |
| 80.1 | Capability-effect greps only the Python files it counts | none observed |
| 81.1 | the skills catalog says when git cannot list its skills, and two texts are co... | none observed |
| 82.1 | the drift check classifies an attended-smoke record | none observed |

## Quality Gates

| Gate | Target | Enforcement |
|------|--------|-------------|
| Unit coverage | ≥80% | Story 19.3 CI gate |
| Integration coverage | ≥70% | Story 19.3 CI gate |
| Forbidden placeholder token | zero occurrences | this generator (hard fail) |
| Idempotent regen | byte-identical on unchanged tree | FR-132 |
| Story-id coverage drift | every epic story id in matrix | `--check` (CAP-5 / Story 19.4) |

## Regeneration

```bash
python _bmad/scripts/bmad_tea_playwright.py --project pyforge-doctor
python _bmad/scripts/bmad_tea_playwright.py --all
python _bmad/scripts/bmad_tea_playwright.py --project pyforge-doctor --check
python _bmad/scripts/bmad_tea_playwright.py --all --check
```

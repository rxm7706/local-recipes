---
title: "Test Architecture — pyforge-doctor"
type: test-architecture
generator: bmad_tea_playwright.py
generator_version: 3.0.0
status: generated
station: doctor
source_fingerprint: d9fd0121074195f4
story_count: 282
test_file_count: 172
coverage_target_unit: ">=80%"
coverage_target_integration: ">=70%"
---

# Test Architecture — PyForge Doctor

This document is **machine-generated** by `bmad_tea_playwright.py` (v3.0.0). Do not hand-edit; re-run the generator after tickets or tests change.

## Executive Summary

- **Station:** `pyforge-doctor`
- **Source:** the initiative's ticket tree (`pyforge.core.ticket_tree`), and each ticket's declared surface
- **Stories parsed:** 282
- **Epics parsed:** 98
- **Test files inventoried:** 172 under `src/shared/packages/pyforge-doctor/tests/`
- **Frameworks:** pytest (unit/integration/meta) + Playwright where present
- **Coverage targets:** unit ≥80%, integration ≥70% (gated by Story 19.3)
- **Source fingerprint:** `d9fd0121074195f4`

## Risk Assessment

### High-risk epics

- Epic 1: Pre-flight Check (walking skeleton)
- Epic 11: Tracked deferred-work entries get periodically re-verified against live code
- Epic 59: Every registered page is read, and the documentation currency checks fail (spec-pyforge-doctor DOCTOR-CAP-84)
- Epic 77: A resolved row carries its proof, and its fix survives the branch (spec-pyforge-doctor DOCTOR-CAP-29 amended; CAP-102)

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
- Epic 24: The coverage gate ships outside every station it judges (spec-coverage-gate-independence GATCOV-CAP-1..3)
- Epic 25: One chain per station — the sprawl gate, the FR check, and a ledger that survives a rebase (spec-one-chain-per-station CHNSTN-CAP-2, CHNSTN-CAP-5, CHNSTN-CAP-3(g))
- Epic 30: The documentation is right, and refreshing it is repeatable (spec-pyforge-doctor DOCTOR-CAP-83, DOCTOR-CAP-84)
- Epic 32: The coverage gate diffs against the remote-tracking ref (spec-coverage-gate-independence GATCOV-CAP-4)
- Epic 34: Every capability ships behind a flag — the rule, the gate outside every station, and the retrofit inventory (spec-feature-flag-governance FTFLAG-CAP-1, FTFLAG-CAP-2, FTFLAG-CAP-7; FTFLAG-CAP-4's gate clause)
- Epic 36: A fold is proven complete before its file moves, and the sibling check follows the archive (spec-one-chain-per-station CHNSTN-CAP-11)
- Epic 41: Phases 4 and 5 of the deferral burn-down: doctor's medium and low deferrals
- Epic 67: The contract mutation tests analyse each module once (spec-pyforge-steward:STEWRD-CAP-175)
- Epic 68: Capability-effect runs a project's git greps side by side (spec-pyforge-steward:STEWRD-CAP-175)
- Epic 69: The chain-currency sweep scans the fleet once (spec-pyforge-steward:STEWRD-CAP-175)
- Epic 70: The flag scripts read each story spec once and each path without walking its parents (spec-pyforge-steward:STEWRD-CAP-175)
- Epic 76: The deferral burn-down closes what is done and fixes what is small
- Epic 89: Three guild rules hold for work built under BMAD v7

### Low-risk epics

- Epic 6: Every verdict comes home (Charter §6, generalized)
- Epic 5: The verdict on the Marshal's own row
- Epic 10: Doctor notices when BMAD-METHOD's own installed core falls behind upstream
- Epic 12: The fleet's own hygiene/verification tooling gets its documented sharp edges fixed
- Epic 18: Doctor owns its skill, persona, and one portal job
- Epic 20: Doctor reads the whole suite and guards the estate's two blind spots
- Epic 21: Realization-gate hygiene (fleet readiness 2026-09-09)
- Epic 22: General documentation stops contradicting itself, and stays that way (spec-general-docs-consistency CAP-1..6)
- Epic 23: Leftover docs fold into Diátaxis (spec-docs-shelf-alignment CAP-1..7)
- Epic 26: The map of what no agent can verify without a live proof (spec-pyforge-doctor DOCTOR-CAP-77)
- Epic 27: A PR is judged at its merge-base, and a merge subject names its station (spec-pyforge-doctor DOCTOR-CAP-78)
- Epic 28: A frontmatter reader that stops at the fence, not at the first dashes (spec-pyforge-doctor DOCTOR-CAP-81)
- Epic 29: The sibling drift check records a human acknowledgement and knows where the sibling went (spec-pyforge-doctor DOCTOR-CAP-82)
- Epic 31: Doctor names the refs it judges by their full refname (spec-pyforge-doctor DOCTOR-CAP-85)
- Epic 33: A recommended follow-up review is carried, checked on every PR (spec-pyforge-doctor DOCTOR-CAP-86)
- Epic 35: Capability-ledger's post-PIN check reads only live Specs (spec-pyforge-doctor DOCTOR-CAP-87)
- Epic 37: The legacy intake-spec tier retires, and the intake inbox keeps only its README (spec-one-chain-per-station CHNSTN-CAP-11)
- Epic 38: Doctor stops letting deferrals and dead checks pile up (spec-pyforge-doctor DOCTOR-CAP-29, DOCTOR-CAP-88, DOCTOR-CAP-42, DOCTOR-CAP-1)
- Epic 39: `pr-preflight` runs every step of the Detectors scripts lane (spec-pyforge-doctor DOCTOR-CAP-42, DOCTOR-CAP-43)
- Epic 40: Phase 2 of the deferral burn-down: doctor's high deferrals
- Epic 42: A repeated frontmatter key in a story spec turns Detectors red (spec-pyforge-doctor DOCTOR-CAP-81, DOCTOR-CAP-86)
- Epic 43: bmad-drift knows the files marshal dispatch writes into Tier-3 (spec-pyforge-doctor DOCTOR-CAP-11, DOCTOR-CAP-12)
- Epic 44: The doctor check speed budget holds under preflight load (spec-pyforge-doctor DOCTOR-CAP-1, NFR-4)
- Epic 45: Doctor names the CI surfaces that drifted, stuck or outlived their review date (spec-pyforge-doctor DOCTOR-CAP-89)
- Epic 46: The env-hygiene scan stops growing with the test suite (spec-pyforge-doctor DOCTOR-CAP-1, NFR-4)
- Epic 47: The Detectors scripts lane finishes inside its timeout (spec-pyforge-doctor DOCTOR-CAP-42, DOCTOR-CAP-43)
- Epic 48: One registry orders the whole Pages site, and a stale site tells on itself (spec-pyforge-doctor DOCTOR-CAP-90, DOCTOR-CAP-91)
- Epic 49: The detector registry finds each detector's task by its path (spec-pyforge-doctor FR-15)
- Epic 50: Every requirement arrow resolves to a defined capability (spec-pyforge-doctor DOCTOR-CAP-92, DOCTOR-CAP-93; FR-14..FR-16)
- Epic 51: The flag inventory and the gate measure the CAP-7 retrofit as ruled (a fix under spec-pyforge-doctor DOCTOR-CAP-20; the Guild flag rule's rulings R4, R6, R8 of 2026-10-26)
- Epic 53: The archived doctor Dreams live in one archive home (spec-one-chain-per-station:CHNSTN-CAP-11)
- Epic 54: The absorbed doctor Spec folders live in one archive home (spec-one-chain-per-station:CHNSTN-CAP-11)
- Epic 55: The repo-scope detectors and the doctor suite answer in seconds (fixes under spec-pyforge-doctor DOCTOR-CAP-20 and DOCTOR-CAP-42; relay of spec-pyforge-steward:STEWRD-CAP-175)
- Epic 56: The cutover's detectors read the real ledger and the writer lock, and a source that measured nothing is never a pass (spec-pyforge-doctor DOCTOR-CAP-93, DOCTOR-CAP-94, DOCTOR-CAP-95, DOCTOR-CAP-100)
- Epic 57: The doctor Spec says what the code does, and its public contract is written once (spec-pyforge-doctor DOCTOR-CAP-96..DOCTOR-CAP-99; decisions D1 and D4)
- Epic 58: The package-local half is the rebuild oracle, and the branch's baselines name only live Specs (spec-pyforge-doctor DOCTOR-CAP-97, DOCTOR-CAP-59)
- Epic 60: The documentation refresh's deferred rows close (spec-pyforge-doctor DOCTOR-CAP-84, DOCTOR-CAP-2, DOCTOR-CAP-3)
- Epic 61: The documentation says what the tree does (spec-pyforge-doctor DOCTOR-CAP-84)
- Epic 62: The kill switch writes the flag tree whole and reports its reason (spec-pyforge-doctor DOCTOR-CAP-96)
- Epic 63: Doctor's verdict takes its exit codes from the declaration (spec-pyforge-steward:STEWRD-CAP-184)
- Epic 64: A tag of another spine is written qualified (spec-one-chain-per-station:CHNSTN-CAP-9)
- Epic 65: Doctor's verbs take both spellings for JSON (spec-pyforge-steward:STEWRD-CAP-185)
- Epic 66: The detector run measures the doctor sources beside the script detectors (spec-pyforge-steward:STEWRD-CAP-175)
- Epic 71: The live writer-lock proof runs on a dispatched branch run (spec-pyforge-doctor DOCTOR-CAP-100)
- Epic 72: The sample's skill-description finding reaches doctor (no capability text moves)
- Epic 73: Doctor's skill citations are checked at their lines (no capability text moves)
- Epic 74: Doctor judges whether herald's outputs are current (spec-pyforge-doctor DOCTOR-CAP-101; DOCTOR-CAP-84 amended)
- Epic 75: Doctor warns once per drifted deck (spec-pyforge-doctor DOCTOR-CAP-101 amended)
- Epic 79: The skills catalog reads only the skill directories git keeps (spec-pyforge-doctor DOCTOR-CAP-84)
- Epic 80: Capability-effect greps only the Python files it counts (spec-pyforge-doctor DOCTOR-CAP-17)
- Epic 81: The review's findings on Stories 79.1 and 80.1 are fixed (spec-pyforge-doctor DOCTOR-CAP-84 and DOCTOR-CAP-17)
- Epic 78: The Cursor pilot's audit closes doctor's four gate gaps (spec-pyforge-doctor DOCTOR-CAP-29 and DOCTOR-CAP-102 amended; CAP-103)
- Epic 82: The drift check classifies an attended-smoke record (spec-pyforge-doctor DOCTOR-CAP-11 and DOCTOR-CAP-12; no capability text moves)
- Epic 83: Doctor's detectors read the v7 ticket tree (spec-pyforge-doctor DOCTOR-CAP-104, DOCTOR-CAP-105 and DOCTOR-CAP-106; DOCTOR-CAP-9, DOCTOR-CAP-11, DOCTOR-CAP-13, DOCTOR-CAP-14, DOCTOR-CAP-18, DOCTOR-CAP-22, DOCTOR-CAP-36, DOCTOR-CAP-42, DOCTOR-CAP-57, DOCTOR-CAP-59, DOCTOR-CAP-73, DOCTOR-CAP-75, DOCTOR-CAP-78, DOCTOR-CAP-79, DOCTOR-CAP-86, DOCTOR-CAP-87, DOCTOR-CAP-88, DOCTOR-CAP-92, DOCTOR-CAP-93, DOCTOR-CAP-95 and DOCTOR-CAP-103 amended; CAP-84, CAP-17, CAP-62 and CAP-11 realized by Story 83.14 with no text change)
- Epic 84: Doctor's converted history passes v7's rules, and the two checks become gates (spec-pyforge-doctor DOCTOR-CAP-107; the rewrite under spec-pyforge-steward:STEWRD-CAP-200)
- Epic 85: The live writer-lock proof runs on a pull request into another base (spec-pyforge-doctor DOCTOR-CAP-100)
- Epic 86: Agent-behaviour rules are checked at the merge bar (DOCTOR-CAP-110 to DOCTOR-CAP-112)
- Epic 87: Doctor runs the specification linter from its own package (DOCTOR-CAP-114)
- Epic 88: Doctor reads a Story's status from its result file (DOCTOR-CAP-115)
- Epic 90: A watch names an upstream release no pack has read (DOCTOR-CAP-116)
- Epic 91: Two checks hold the ruled names and the dated records (DOCTOR-CAP-117, DOCTOR-CAP-118)
- Epic 92: A Story cover sits in its epic, and a mint runs the linter (DOCTOR-CAP-119, DOCTOR-CAP-120)
- Epic 93: Classify reads a ticket-tree result file (DOCTOR-CAP-121)
- Epic 96: The flag rule holds permanent flags and gate flags (DOCTOR-CAP-124)
- Epic 94: Doctor narrows its docs checks and runs fleet-wide checks after the merge (DOCTOR-CAP-122)
- Epic 95: Parallel planning keeps records and ids apart (DOCTOR-CAP-123)
- Epic 97: Every capability sits behind a flag (DOCTOR-CAP-125)
- Epic 98: The orphan check treats oracle-map and contract as conventional folders (DOCTOR-CAP-42)
- Epic 99: Doctor check speed budget warns over five seconds and fails over ten (DOCTOR-CAP-1)

## Test Inventory

| Relative path | Level | Linked stories |
|---------------|-------|----------------|
| `src/shared/packages/pyforge-doctor/tests/meta/test_atlas_sole_mcp_import.py` | meta | none observed |
| `src/shared/packages/pyforge-doctor/tests/meta/test_bmad_drift_tier3_marshal_shapes.py` | meta | 82.1, 83.8, 83.12 |
| `src/shared/packages/pyforge-doctor/tests/meta/test_cli_bridge_sole_subprocess.py` | meta | none observed |
| `src/shared/packages/pyforge-doctor/tests/meta/test_coverage_gate_stays_outside_every_station.py` | meta | none observed |
| `src/shared/packages/pyforge-doctor/tests/meta/test_docs_currency_generator_trust.py` | meta | none observed |
| `src/shared/packages/pyforge-doctor/tests/meta/test_docs_currency_pixi_on_demand.py` | meta | none observed |
| `src/shared/packages/pyforge-doctor/tests/meta/test_env_hygiene_no_execution.py` | meta | none observed |
| `src/shared/packages/pyforge-doctor/tests/meta/test_epics_status_tracks_the_ledger.py` | meta | 83.12 |
| `src/shared/packages/pyforge-doctor/tests/meta/test_flag_gate_stays_outside_every_station.py` | meta | none observed |
| `src/shared/packages/pyforge-doctor/tests/meta/test_gate_flag_registry.py` | meta | none observed |
| `src/shared/packages/pyforge-doctor/tests/meta/test_hatchling_floor_agrees.py` | meta | none observed |
| `src/shared/packages/pyforge-doctor/tests/meta/test_no_reader_reaches_a_skill_through_a_harness_folder.py` | meta | 83.14 |
| `src/shared/packages/pyforge-doctor/tests/meta/test_no_source_reads_a_retired_planning_path.py` | meta | 83.1, 83.2, 83.12, 83.15 |
| `src/shared/packages/pyforge-doctor/tests/meta/test_no_unheld_copy_of_a_roster_list.py` | meta | none observed |
| `src/shared/packages/pyforge-doctor/tests/meta/test_no_warden_import.py` | meta | none observed |
| `src/shared/packages/pyforge-doctor/tests/meta/test_package_half_is_the_oracle.py` | meta | 57.3, 69.1, 83.8 |
| `src/shared/packages/pyforge-doctor/tests/meta/test_portal_fleet_pulse.py` | meta | 83.12 |
| `src/shared/packages/pyforge-doctor/tests/meta/test_preflight_mirrors_scripts_suite.py` | meta | none observed |
| `src/shared/packages/pyforge-doctor/tests/meta/test_prescribe_pure_function.py` | meta | none observed |
| `src/shared/packages/pyforge-doctor/tests/meta/test_public_contract.py` | meta | 57.2, 67.1, 83.12 |
| `src/shared/packages/pyforge-doctor/tests/meta/test_read_only_guard.py` | meta | 62.1, 76.2 |
| `src/shared/packages/pyforge-doctor/tests/meta/test_refs_are_full_refnames.py` | meta | none observed |
| `src/shared/packages/pyforge-doctor/tests/meta/test_score_pure_function.py` | meta | none observed |
| `src/shared/packages/pyforge-doctor/tests/meta/test_skf_domain_skill.py` | meta | 83.12 |
| `src/shared/packages/pyforge-doctor/tests/meta/test_source_independence.py` | meta | 21.17, 83.1, 83.2, 83.11, 84.5 |
| `src/shared/packages/pyforge-doctor/tests/meta/test_sources_warden_no_subprocess.py` | meta | none observed |
| `src/shared/packages/pyforge-doctor/tests/meta/test_station_persona.py` | meta | 83.12 |
| `src/shared/packages/pyforge-doctor/tests/meta/test_store_keeps_one_project_name_helper.py` | meta | 83.17 |
| `src/shared/packages/pyforge-doctor/tests/meta/test_verdict_narrows_warden.py` | meta | none observed |
| `src/shared/packages/pyforge-doctor/tests/meta/test_verdict_reads_the_exit_declaration.py` | meta | 63.1 |
| `src/shared/packages/pyforge-doctor/tests/meta/test_verdict_sole_ownership.py` | meta | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_capability_ledger.py` | unit | 56.2, 83.3, 83.12 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_check_speed_budget.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_checks_env_hygiene.py` | unit | 58.2 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_checks_registry.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_cli_backlog_intake.py` | unit | 83.7 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_cli_bridge.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_cli_check.py` | unit | 84.5 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_cli_diagnose.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_cli_monitor.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_cutover_parity_chain_and_deps.py` | unit | 83.2 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_cutover_parity_spec_surface.py` | unit | 83.4, 84.5 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_derived_flag_checks_flag.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_detector_incident_log.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_feed_status.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_flag_kill_switch.py` | unit | 58.2, 62.1 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_fleet_scan_currency_feeds.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_fleet_scan_pitch_roster.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_fleet_surface.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_gate_flag_reader.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_gate_flag_reader_flag.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_hooks_plugins.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_hygiene_definitions.py` | unit | 58.1, 83.12 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_landing_evidence_conformance.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_live_capability_ledger_case_list.py` | unit | 56.2, 83.3 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_live_checks_env_hygiene.py` | unit | 58.2 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_live_cutover_ledger.py` | unit | 57.3, 83.12 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_live_flag_kill_switch.py` | unit | 58.2, 62.1 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_live_hygiene_definitions.py` | unit | 58.1 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_live_memlog_bookkeeping.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_bmad_method.py` | unit | 58.2, 83.9 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_board.py` | unit | 58.1, 83.2, 84.5 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_board_chain_layers_audit.py` | unit | 58.1, 69.1, 83.10 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_capability_effect_caller_reach.py` | unit | 58.1, 83.3, 83.12 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_chain_deferred_work.py` | unit | 58.1, 76.2, 77.1, 83.7 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_chain_dreams_hygiene.py` | unit | 58.1 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_chain_due_for_verification.py` | unit | 58.1, 83.7 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_chain_source_spec_resolution.py` | unit | 58.1, 83.12, 84.5 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_chain_spec_surface.py` | unit | 58.1, 83.4, 84.5 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_ci_pause_drift.py` | unit | 58.2 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_docs_shelf.py` | unit | 58.2 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_factory.py` | unit | 58.2 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_general_docs_consistency.py` | unit | 58.2 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_home_path_citations.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_hygiene.py` | unit | 58.1 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_ledger.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_live_proof_surfaces.py` | unit | 58.2, 74.2 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_one_chain.py` | unit | 58.1, 83.3 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_one_chain_fold_complete.py` | unit | 58.1 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_one_chain_fr_arrows.py` | unit | 58.1, 83.3 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_one_chain_standard.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_pages_liveness.py` | unit | 58.2 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_policy_enforcers.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_status_body_consistency.py` | unit | 58.1 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_status_body_open_questions.py` | unit | 58.1, 83.13 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_status_body_promissory.py` | unit | 58.1 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_status_body_status_comment.py` | unit | 58.1 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_ticket_trace.py` | unit | 83.11, 84.3 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_live_spec_surface_stamp_removed.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_main_stub.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_memlog_bookkeeping.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_models.py` | unit | 21.17, 56.3, 56.5, 83.11 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_multi_key_flags_flag.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_narrowed_docs_checks_flag.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_parallel_planning_flag.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_permanent_flags_flag.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_prescribe_partition.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_prescribe_rank.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_prescribe_root_cause.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_prescribe_safe_upgrade.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_refs_full_refnames.py` | unit | 83.5 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_score.py` | unit | 56.3 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_atlas.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_atlas_watch_axes.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_backlog_intake.py` | unit | 83.7 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_bmad_config.py` | unit | 56.4 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_bmad_method.py` | unit | 58.2, 83.9, 84.5 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_board.py` | unit | 58.1, 83.2 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_board_chain_completeness.py` | unit | 56.4, 83.2, 83.15, 84.5, 84.7 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_board_chain_layers_audit.py` | unit | 58.1, 69.1, 83.10, 83.12 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_board_check_layout.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_board_dashboard_drift.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_burn_down_audit.py` | unit | 83.6 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_burn_down_audit_detectors_row.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_capability_companion.py` | unit | 84.6 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_capability_effect_caller_reach.py` | unit | 56.4, 58.1, 68.1, 76.2, 80.1, 83.3, 83.15 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_capability_effect_verified.py` | unit | 56.4, 83.3, 84.5 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_capability_readers_v7.py` | unit | 83.3 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain.py` | unit | 83.12 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_bullet_deferrals.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_deferred_work.py` | unit | 56.4, 58.1, 83.6, 83.7, 83.17, 84.5 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_dream_chain.py` | unit | 56.4, 83.3 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_dreams_hygiene.py` | unit | 56.4, 58.1, 83.3 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_due_for_verification.py` | unit | 58.1, 83.7 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_frontmatter_parse.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_source_spec_resolution.py` | unit | 58.1, 83.12 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_spec_surface.py` | unit | 58.1, 83.4 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_ci_pause_drift.py` | unit | 58.2 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_deck_currency.py` | unit | 75.1 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_deps_forward_dependency.py` | unit | 56.4, 83.2 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_dispatch.py` | unit | 21.17, 56.4, 56.5, 78.2, 83.11 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_docs_currency.py` | unit | 21.17, 30.6, 58.2, 59.9, 74.2, 83.12, 84.5 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_docs_map_hygiene.py` | unit | 58.2 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_docs_shelf.py` | unit | 56.4, 58.2 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_factory.py` | unit | 58.2, 82.1, 93.1 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_frontmatter_duplicate_keys.py` | unit | 56.4, 83.6 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_frozen_path.py` | unit | 56.1 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_general_docs_consistency.py` | unit | 56.4, 58.2 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_home_path_citations.py` | unit | 86.2 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_honest_reads_41_2.py` | unit | 41.2, 56.4, 83.5 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_hunk_survival.py` | unit | 83.7 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_hunk_survival_citations.py` | unit | 78.1, 83.7, 84.5 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_hunk_survival_counts.py` | unit | 78.2, 83.7 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_hygiene.py` | unit | 56.4, 58.1 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_id_mint_collision.py` | unit | 86.1 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_ledger.py` | unit | 83.5 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_ledger_direction.py` | unit | 56.4, 58.1, 83.5 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_live_proof_surfaces.py` | unit | 58.2 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_marshal_story_status.py` | unit | 56.4, 83.5 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_marshal_story_status_loop_home.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_one_chain.py` | unit | 56.4, 58.1, 83.3, 83.5 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_one_chain_fold_complete.py` | unit | 56.4, 58.1 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_one_chain_fr_arrows.py` | unit | 56.4, 58.1, 83.3 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_pages_liveness.py` | unit | 58.2 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_plan_status.py` | unit | 83.5 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_platform_policy.py` | unit | 56.4 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_policy_enforcers.py` | unit | 86.3 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_registry.py` | unit | 21.17, 56.5, 69.1, 83.11 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_sibling_dreams.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_spec_lint.py` | unit | 83.11, 83.12, 84.4 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_status_body_consistency.py` | unit | 56.4, 58.1, 83.5 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_status_body_open_questions.py` | unit | 58.1, 83.5, 83.13, 84.5 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_status_body_promissory.py` | unit | 58.1, 83.5 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_status_body_status_comment.py` | unit | 58.1, 83.5, 83.17 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_store.py` | unit | 6.14, 83.1, 83.2, 83.3, 83.4, 83.5, 83.6, 83.7, 83.11, 83.12, 83.17, 84.5 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_ticket_trace.py` | unit | 83.11, 83.12, 84.3 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_unmeasured.py` | unit | 21.17, 56.4, 56.5, 78.2 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_warden.py` | unit | none observed |
| `src/shared/packages/pyforge-doctor/tests/unit/test_sources_writer_lock.py` | unit | 56.5, 83.12 |
| `src/shared/packages/pyforge-doctor/tests/unit/test_speed_budget_judgment.py` | unit | none observed |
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
| 6.14 | `doctor check` fits its five-second CPU budget again on the folded tree | `src/shared/packages/pyforge-doctor/tests/unit/test_sources_store.py` |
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
| 21.17 | The pixi-currency staleness check retires with the campaigns it watched | `src/shared/packages/pyforge-doctor/tests/meta/test_source_independence.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_models.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_dispatch.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_docs_currency.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_registry.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_unmeasured.py` |
| 21.18 | A verbatim fold is history: the realized check skips its paragraphs | none observed |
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
| 30.6 | The docs generators stop writing a stamp into `docs/map.yaml`, and a page's o... | `src/shared/packages/pyforge-doctor/tests/unit/test_sources_docs_currency.py` |
| 30.7 | The cheat sheet lists every command and every MCP tool, and doctor's kill swi... | none observed |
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
| 56.1 | frozen-path-changed reads the ledger's rebuilding rows, not a manifest that n... | `src/shared/packages/pyforge-doctor/tests/unit/test_sources_frozen_path.py` |
| 56.2 | capability-ledger judges every v1 row by its Spec heading, its mode and its e... | `src/shared/packages/pyforge-doctor/tests/unit/test_capability_ledger.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_live_capability_ledger_case_list.py` |
| 56.3 | The aggregate reads a source that measured nothing as unmeasured, never pass | `src/shared/packages/pyforge-doctor/tests/unit/test_models.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_score.py` |
| 56.4 | A source that finds no subject says so, in one cannot-evaluate warning | `src/shared/packages/pyforge-doctor/tests/unit/test_sources_bmad_config.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_board_chain_completeness.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_capability_effect_caller_reach.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_capability_effect_verified.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_deferred_work.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_dream_chain.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_dreams_hygiene.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_deps_forward_dependency.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_dispatch.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_docs_shelf.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_frontmatter_duplicate_keys.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_general_docs_consistency.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_honest_reads_41_2.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_hygiene.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_ledger_direction.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_marshal_story_status.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_one_chain.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_one_chain_fold_complete.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_one_chain_fr_arrows.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_platform_policy.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_status_body_consistency.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_unmeasured.py` |
| 56.5 | A chain write on a checkout that is not the writer is a named finding | `src/shared/packages/pyforge-doctor/tests/unit/test_models.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_dispatch.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_registry.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_unmeasured.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_writer_lock.py` |
| 57.1 | The doctor Spec's markers and text say what the code does | none observed |
| 57.2 | Doctor's public contract is one companion file, and a meta-test reds what it ... | `src/shared/packages/pyforge-doctor/tests/meta/test_public_contract.py` |
| 57.3 | Doctor's chain closes: the oracle meta-test, the live ledger proof, the new c... | `src/shared/packages/pyforge-doctor/tests/meta/test_package_half_is_the_oracle.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_live_cutover_ledger.py` |
| 58.1 | The chain, ledger, board and one-chain tests that build their own tree run in... | `src/shared/packages/pyforge-doctor/tests/unit/test_hygiene_definitions.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_live_hygiene_definitions.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_board.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_board_chain_layers_audit.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_capability_effect_caller_reach.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_chain_deferred_work.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_chain_dreams_hygiene.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_chain_due_for_verification.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_chain_source_spec_resolution.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_chain_spec_surface.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_hygiene.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_one_chain.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_one_chain_fold_complete.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_one_chain_fr_arrows.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_status_body_consistency.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_status_body_open_questions.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_status_body_promissory.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_status_body_status_comment.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_board.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_board_chain_layers_audit.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_capability_effect_caller_reach.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_deferred_work.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_dreams_hygiene.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_due_for_verification.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_source_spec_resolution.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_spec_surface.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_hygiene.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_ledger_direction.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_one_chain.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_one_chain_fold_complete.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_one_chain_fr_arrows.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_status_body_consistency.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_status_body_open_questions.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_status_body_promissory.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_status_body_status_comment.py` |
| 58.2 | The docs, factory, method, env-hygiene and Pages tests that build their own t... | `src/shared/packages/pyforge-doctor/tests/unit/test_checks_env_hygiene.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_flag_kill_switch.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_live_checks_env_hygiene.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_live_flag_kill_switch.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_bmad_method.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_ci_pause_drift.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_docs_shelf.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_factory.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_general_docs_consistency.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_live_proof_surfaces.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_pages_liveness.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_bmad_method.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_ci_pause_drift.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_docs_currency.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_docs_map_hygiene.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_docs_shelf.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_factory.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_general_docs_consistency.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_live_proof_surfaces.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_pages_liveness.py` |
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
| 59.9 | docs-currency reads a source last touched by the root commit as current | `src/shared/packages/pyforge-doctor/tests/unit/test_sources_docs_currency.py` |
| 59.10 | docs currency does not check a cited path under `.agents/` | none observed |
| 60.1 | doctor monitor, diagnose and check say only what is true | none observed |
| 60.2 | docs-currency measures before it trusts git, and the generators stamp what th... | none observed |
| 60.3 | The shelf follows its own style guide, and the manticore and antigravity page... | none observed |
| 60.4 | Doctor's chain closes: CAP-84 reads shipped and the incident log's home is se... | none observed |
| 61.1 | The shelf, the front doors and the dossier say what the tree does | none observed |
| 62.1 | The kill switch writes the flag tree whole and reports its reason | `src/shared/packages/pyforge-doctor/tests/meta/test_read_only_guard.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_flag_kill_switch.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_live_flag_kill_switch.py` |
| 63.1 | Doctor's verdict takes its exit codes from the declaration | `src/shared/packages/pyforge-doctor/tests/meta/test_verdict_reads_the_exit_declaration.py` |
| 64.1 | Doctor's source cites marshal's and the cutover's decisions qualified | none observed |
| 65.1 | Doctor's verbs take both spellings for JSON | none observed |
| 66.1 | The detector run measures the doctor sources beside the script detectors | none observed |
| 67.1 | The contract mutation tests analyse each module once | `src/shared/packages/pyforge-doctor/tests/meta/test_public_contract.py` |
| 68.1 | Capability-effect runs a project's git greps side by side | `src/shared/packages/pyforge-doctor/tests/unit/test_sources_capability_effect_caller_reach.py` |
| 69.1 | The chain-currency sweep scans the fleet once | `src/shared/packages/pyforge-doctor/tests/meta/test_package_half_is_the_oracle.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_board_chain_layers_audit.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_board_chain_layers_audit.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_registry.py` |
| 70.1 | The flag scripts read each story spec once and each path without walking its ... | none observed |
| 71.1 | The live writer-lock proof runs on a dispatched branch run | none observed |
| 72.1 | Doctor's skill description says the persona consults it | none observed |
| 73.1 | Doctor's skill citations are checked at their lines | none observed |
| 74.1 | Doctor judges whether herald outputs are current and names drift in fleet-pic... | none observed |
| 74.2 | docs-currency covers the herald pages and the roadmap, and the Design-bridge ... | `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_live_proof_surfaces.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_docs_currency.py` |
| 75.1 | Doctor warns once per drifted deck | `src/shared/packages/pyforge-doctor/tests/unit/test_sources_deck_currency.py` |
| 76.1 | the ledger closes the rows the burn-down found done | none observed |
| 76.2 | the burn-down's quick fixes | `src/shared/packages/pyforge-doctor/tests/meta/test_read_only_guard.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_chain_deferred_work.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_capability_effect_caller_reach.py` |
| 77.1 | deferred-work-check holds a resolution line to the evidence its verdict needs | `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_chain_deferred_work.py` |
| 77.2 | a resolved row's fix survives the branch and a test-only row touches only tests | none observed |
| 77.3 | a marked import a later commit takes out undoes no fix | none observed |
| 78.1 | a resolution line a branch writes cites only what exists | `src/shared/packages/pyforge-doctor/tests/unit/test_sources_hunk_survival_citations.py` |
| 78.2 | hunk survival counts a repeated line and fails closed in CI | `src/shared/packages/pyforge-doctor/tests/unit/test_sources_dispatch.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_hunk_survival_counts.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_unmeasured.py` |
| 78.3 | a burn-down story cannot read done with an empty audit | none observed |
| 79.1 | The skills catalog reads only the skill directories git keeps | none observed |
| 80.1 | Capability-effect greps only the Python files it counts | `src/shared/packages/pyforge-doctor/tests/unit/test_sources_capability_effect_caller_reach.py` |
| 81.1 | the skills catalog says when git cannot list its skills, and two texts are co... | none observed |
| 82.1 | the drift check classifies an attended-smoke record | `src/shared/packages/pyforge-doctor/tests/meta/test_bmad_drift_tier3_marshal_shapes.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_factory.py` |
| 83.1 | A fixture ticket tree, the store adapter and a guard that names every retired... | `src/shared/packages/pyforge-doctor/tests/meta/test_no_source_reads_a_retired_planning_path.py`, `src/shared/packages/pyforge-doctor/tests/meta/test_source_independence.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_store.py` |
| 83.2 | Chain-completeness and forward-dependency judge entries and plans | `src/shared/packages/pyforge-doctor/tests/meta/test_no_source_reads_a_retired_planning_path.py`, `src/shared/packages/pyforge-doctor/tests/meta/test_source_independence.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_cutover_parity_chain_and_deps.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_board.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_board.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_board_chain_completeness.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_deps_forward_dependency.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_store.py` |
| 83.3 | The capability and requirement readers read prefixed ids, and the guild's Spe... | `src/shared/packages/pyforge-doctor/tests/unit/test_capability_ledger.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_live_capability_ledger_case_list.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_capability_effect_caller_reach.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_one_chain.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_one_chain_fr_arrows.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_capability_effect_caller_reach.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_capability_effect_verified.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_capability_readers_v7.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_dream_chain.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_dreams_hygiene.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_one_chain.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_one_chain_fr_arrows.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_store.py` |
| 83.4 | Spec-surface reads the surface from the initiative ticket, and its baseline i... | `src/shared/packages/pyforge-doctor/tests/unit/test_cutover_parity_spec_surface.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_chain_spec_surface.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_spec_surface.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_store.py` |
| 83.5 | The ledger and status detectors read a plan's status | `src/shared/packages/pyforge-doctor/tests/unit/test_refs_full_refnames.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_honest_reads_41_2.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_ledger.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_ledger_direction.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_marshal_story_status.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_one_chain.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_plan_status.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_status_body_consistency.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_status_body_open_questions.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_status_body_promissory.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_status_body_status_comment.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_store.py` |
| 83.6 | The story spec readers read build plans and story files, the flag gate among ... | `src/shared/packages/pyforge-doctor/tests/unit/test_sources_burn_down_audit.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_deferred_work.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_frontmatter_duplicate_keys.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_store.py` |
| 83.7 | Deferred work is read from a plan's deferred list and the initiative's ledger | `src/shared/packages/pyforge-doctor/tests/unit/test_cli_backlog_intake.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_chain_deferred_work.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_chain_due_for_verification.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_backlog_intake.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_deferred_work.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_due_for_verification.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_hunk_survival.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_hunk_survival_citations.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_hunk_survival_counts.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_store.py` |
| 83.8 | The drift check and the hygiene sweep know the ticket tree's shapes | `src/shared/packages/pyforge-doctor/tests/meta/test_bmad_drift_tier3_marshal_shapes.py`, `src/shared/packages/pyforge-doctor/tests/meta/test_package_half_is_the_oracle.py` |
| 83.9 | The version-drift check reads the skills lock and the module records | `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_bmad_method.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_bmad_method.py` |
| 83.10 | The chain-currency sweep and its runbook follow the stages the ticket tree holds | `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_board_chain_layers_audit.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_board_chain_layers_audit.py` |
| 83.11 | Ticket trace and spec lint are Doctor sources, advisory | `src/shared/packages/pyforge-doctor/tests/meta/test_source_independence.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_ticket_trace.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_models.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_dispatch.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_registry.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_spec_lint.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_store.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_ticket_trace.py` |
| 83.12 | Doctor's contract, skill and pages say what the sources read, and the guard's... | `src/shared/packages/pyforge-doctor/tests/meta/test_bmad_drift_tier3_marshal_shapes.py`, `src/shared/packages/pyforge-doctor/tests/meta/test_epics_status_tracks_the_ledger.py`, `src/shared/packages/pyforge-doctor/tests/meta/test_no_source_reads_a_retired_planning_path.py`, `src/shared/packages/pyforge-doctor/tests/meta/test_portal_fleet_pulse.py`, `src/shared/packages/pyforge-doctor/tests/meta/test_public_contract.py`, `src/shared/packages/pyforge-doctor/tests/meta/test_skf_domain_skill.py`, `src/shared/packages/pyforge-doctor/tests/meta/test_station_persona.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_capability_ledger.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_hygiene_definitions.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_live_cutover_ledger.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_capability_effect_caller_reach.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_chain_source_spec_resolution.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_board_chain_layers_audit.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_source_spec_resolution.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_docs_currency.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_spec_lint.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_store.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_ticket_trace.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_writer_lock.py` |
| 83.13 | A memlog question closes only on a decision that names it | `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_status_body_open_questions.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_status_body_open_questions.py` |
| 83.14 | Doctor's readers of the skill tree read `.agents/skills/` | `src/shared/packages/pyforge-doctor/tests/meta/test_no_reader_reaches_a_skill_through_a_harness_folder.py` |
| 83.15 | The flag inventory joins capabilities through the initiative ticket's require... | `src/shared/packages/pyforge-doctor/tests/meta/test_no_source_reads_a_retired_planning_path.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_board_chain_completeness.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_capability_effect_caller_reach.py` |
| 83.16 | A moved or reordered line is code, not a citation rewrite, in the fleet scan'... | none observed |
| 83.17 | Doctor's store keeps one project-name helper and one folder-and-prefix pair | `src/shared/packages/pyforge-doctor/tests/meta/test_store_keeps_one_project_name_helper.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_deferred_work.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_status_body_status_comment.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_store.py` |
| 84.1 | Doctor's requirement lines pass the specification linter | none observed |
| 84.2 | Doctor's plans and entries pass the coverage trace | none observed |
| 84.3 | Ticket trace fails a pull request once its count is zero | `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_ticket_trace.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_ticket_trace.py` |
| 84.4 | Spec lint fails a pull request once its count is zero | `src/shared/packages/pyforge-doctor/tests/unit/test_sources_spec_lint.py` |
| 84.5 | doctor's open deferral rows from the move's Epic are triaged | `src/shared/packages/pyforge-doctor/tests/meta/test_source_independence.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_cli_check.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_cutover_parity_spec_surface.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_board.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_chain_source_spec_resolution.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_chain_spec_surface.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_bmad_method.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_board_chain_completeness.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_capability_effect_verified.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_deferred_work.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_docs_currency.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_hunk_survival_citations.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_status_body_open_questions.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_store.py` |
| 84.6 | doctor's capability readers read a capability's former text from its initiati... | `src/shared/packages/pyforge-doctor/tests/unit/test_sources_capability_companion.py` |
| 84.7 | Chain-completeness accepts the ids a Parked or Dropped line names | `src/shared/packages/pyforge-doctor/tests/unit/test_sources_board_chain_completeness.py` |
| 85.1 | The live writer-lock proof runs on a pull request into another base | none observed |
| 86.1 | an id two branches mint with different text fails at the merge bar | `src/shared/packages/pyforge-doctor/tests/unit/test_sources_id_mint_collision.py` |
| 86.2 | no repo document cites a home-directory or private-memory file | `src/shared/packages/pyforge-doctor/tests/unit/test_sources_home_path_citations.py` |
| 86.3 | each AGENTS.md Policy line names its enforcer | `src/shared/packages/pyforge-doctor/tests/unit/test_sources_policy_enforcers.py` |
| 87.1 | the specification linter runs from Doctor's package | none observed |
| 88.1 | the ledger checks see a Story whose status sits in a result file | none observed |
| 88.2 | spec-lint reads a result-only Story's status | none observed |
| 89.1 | no reader keeps a hand-typed copy of a value the Charter fixes | none observed |
| 89.2 | a Story built under BMAD v7 is in the flag gate's scope | none observed |
| 89.3 | the chain standard draws the v7 tree | none observed |
| 89.4 | a branch that names no station is not deleted while its Story is open at anot... | none observed |
| 89.5 | the roster-copy scan reads files that are not Python | none observed |
| 89.6 | the branch sweep reads every pull request of a branch, and a missing ticket l... | none observed |
| 89.7 | the lists of the stations in pixi.toml are held to the roster | none observed |
| 89.8 | the closed list of flag exemptions holds a value for a product that stands alone | none observed |
| 90.1 | a watch a person starts names an upstream release no pack has read | none observed |
| 91.1 | two checks hold the ruled names and the dated records | none observed |
| 92.1 | a story cover sits in its epic and a mint runs the linter | none observed |
| 93.1 | classify a ticket-tree Story result file as a run result | `src/shared/packages/pyforge-doctor/tests/unit/test_sources_factory.py` |
| 94.1 | the spec-surface stamp is removed | none observed |
| 95.1 | bookkeeping memlog entries go to per-Story files | none observed |
| 96.1 | a permanent flag has no cleanup clock | none observed |
| 96.2 | a story declares several flags and no new exemption | none observed |
| 96.3 | flag registry checks derive from the registry | none observed |
| 96.4 | each gate reads one on-or-off switch from main | none observed |
| 98.1 | the orphan check treats oracle-map and contract as conventional folders | none observed |
| 99.1 | the speed budget warns over five seconds and fails over ten | none observed |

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
python scripts/bmad_tea_playwright.py --project pyforge-doctor
python scripts/bmad_tea_playwright.py --all
python scripts/bmad_tea_playwright.py --project pyforge-doctor --check
python scripts/bmad_tea_playwright.py --all --check
```

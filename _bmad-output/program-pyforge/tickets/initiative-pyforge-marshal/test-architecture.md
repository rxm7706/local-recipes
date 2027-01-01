---
title: "Test Architecture — pyforge-marshal"
type: test-architecture
generator: bmad_tea_playwright.py
generator_version: 3.0.0
status: generated
station: marshal
source_fingerprint: 1256b32897773b8d
story_count: 644
test_file_count: 352
coverage_target_unit: ">=80%"
coverage_target_integration: ">=70%"
---

# Test Architecture — PyForge Marshal

This document is **machine-generated** by `bmad_tea_playwright.py` (v3.0.0). Do not hand-edit; re-run the generator after tickets or tests change.

## Executive Summary

- **Station:** `pyforge-marshal`
- **Source:** the initiative's ticket tree (`pyforge.core.ticket_tree`), and each ticket's declared surface
- **Stories parsed:** 644
- **Epics parsed:** 145
- **Test files inventoried:** 352 under `src/shared/packages/pyforge-marshal/tests/`
- **Frameworks:** pytest (unit/integration/meta) + Playwright where present
- **Coverage targets:** unit ≥80%, integration ≥70% (gated by Story 19.3)
- **Source fingerprint:** `1256b32897773b8d`

## Risk Assessment

### High-risk epics

- Epic 2: Gates you can run
- Epic 20: The loop cannot lose work, and a landing is always recognizable
- Epic 50: The landing self-drives — what the first autonomous drain still needed a human for (spec-pyforge-marshal MARSHL-CAP-244..248)
- Epic 51: The landing self-drives, second round — what the second autonomous drain still needed a human for (spec-pyforge-marshal MARSHL-CAP-249..256)
- Epic 110: Every pre-rule marshal runtime capability sits behind a kill switch (37 flags, one per CAP; the Guild flag rule's retrofit capability, Q6)

### Medium-risk epics

- Epic 1: Provisioned, verified loop homes
- Epic 6: Portability proven
- Epic 3: Supervised unattended runs
- Epic 4: Landing with a durable paper trail
- Epic 5: Fleet visibility
- Epic 14: The shared floor — pyforge-core
- Epic 7: Foundation & the Write Guard
- Epic 8: The Managed-Region Engine
- Epic 9: Detect & Plan
- Epic 10: Materialize & the Core Verbs
- Epic 12: Packaging, Oracle & Hardening
- Epic 13: Surface drift reconciliation — a gate that can be cleared, a signal that can be trusted
- Epic 15: Fleet operations run themselves
- Epic 16: The board derives truth
- Epic 17: Instruments verified, chains regenerable
- Epic 18: The governed tool surface
- Epic 19: The testing charter, enforced
- Epic 21: The planning chain regenerates itself, and audits whether it's coherent
- Epic 22: Single-story dispatch is a marshal verb, not a session's discipline
- Epic 23: Velocity captures hand-driven work
- Epic 26: Loop/runner hook spec
- Epic 27: Marshal owns its skill, persona, and one portal job
- Epic 29: A harness halt of `done` ends the session, not the review
- Epic 31: TEA replaces the generator, and marshal's own estate is cutover-ready
- Epic 33: Token economy in effect
- Epic 34: Launch-environment integrity — no silent-success failure and no orphaned worktree
- Epic 35: The templated merge-subject shape never masquerades as a same-numbered story from another project
- Epic 37: The chain audited against the code (spec-artifact-chain-reconciliation CAP-1..8)
- Epic 39: `marshal status` recovers from a poisoned harness run id (spec-marshal-status-harness-run-id-poisoning CAP-1..2)
- Epic 40: The genesis-installer name retires completely (spec-genesis-installer-name-retirement CAP-1..8)
- Epic 41: Every planning tree tells the truth about itself (spec-bmad-output-hygiene CAP-1..12)
- Epic 42: spec-surface tolerates governed overlap (spec-surface-overlap-tolerance CAP-1..2)
- Epic 43: The citation detector shows everything it knows (spec-fleet-consistency-standard CAP-6, fix)
- Epic 44: The operator stops re-pasting the status prompt — marshal watches its own runs (spec-marshal-run-watch CAP-1..5)
- Epic 45: BMAD from inside Cursor's own chat (spec-bmad-cursor-interactive-routing CAP-2..4)
- Epic 47: The review bot remembers the correction you gave two weeks ago (spec-marshal-recall-in-the-loop CAP-1..4)
- Epic 52: The shared floor is enforced where the build happens (spec-pyforge-core CORE-CAP-8..9)
- Epic 53: The dispatch landing pays its own surface tax (spec-pyforge-marshal MARSHL-CAP-261)
- Epic 54: The hand ledger sync repairs its own feed drift (spec-pyforge-marshal MARSHL-CAP-265)
- Epic 55: Wire and structure-graph roll out fleet-wide, finishing 28.32's deferred scope (token-economy CAP-3)
- Epic 56: A landing refusal outlives the landing — status reports it superseded (spec-pyforge-marshal MARSHL-CAP-266)
- Epic 57: A loop-home refresh does not pay a preflight for `main`'s own commits (spec-pyforge-marshal MARSHL-CAP-267)
- Epic 58: The landing heal sees the conflicts it was built to heal (spec-pyforge-marshal MARSHL-CAP-268)
- Epic 59: The ledger union heal merges the base, so the merge it retries is clean (spec-pyforge-marshal MARSHL-CAP-269)
- Epic 60: Marshal names the remote's branch, never a name something local can wear (spec-pyforge-marshal MARSHL-CAP-270)
- Epic 61: Marshal names its own branches too, never a name a tag can wear (spec-pyforge-marshal MARSHL-CAP-271)
- Epic 62: The shared test kit's branch guards diff against the remote (spec-pyforge-marshal MARSHL-CAP-272)
- Epic 63: The station-tests lane picks suites from the remote-tracking ref (spec-pyforge-core CORE-CAP-10)
- Epic 64: A dispatch carries its own scope, never the shared marker (spec-pyforge-marshal MARSHL-CAP-273)
- Epic 65: A drain can be asked what it would dispatch before it launches anything (spec-pyforge-marshal MARSHL-CAP-274)
- Epic 66: A follow-up review a landing recommends is carried, never dropped (spec-pyforge-marshal MARSHL-CAP-275)
- Epic 67: A landed dispatch reads completed whatever state the primary checkout is in (spec-pyforge-marshal MARSHL-CAP-276)
- Epic 68: A landing's ledger promotion reaches origin/main, and a failed one is never silent (spec-pyforge-marshal MARSHL-CAP-277)
- Epic 70: Seed check judges the paths the manifest means (spec-pyforge-marshal MARSHL-CAP-279)
- Epic 71: The front door names the environment a roster station runs in (spec-pyforge-core CORE-CAP-11)
- Epic 72: The dispatch supervisor judges merge facts from origin/main (spec-pyforge-marshal MARSHL-CAP-280)
- Epic 73: A drain runs the follow-up review a landed story recommended (spec-pyforge-marshal MARSHL-CAP-281)
- Epic 74: Every capability ships behind a flag — the fixture, the dispatch refusal and the mandate (spec-feature-flag-governance FTFLAG-CAP-4, FTFLAG-CAP-3, FTFLAG-CAP-6)
- Epic 75: The console keeps archived Dreams and their Spec owners when Dreams move to the archive (spec-one-chain-per-station CHNSTN-CAP-11)
- Epic 76: The drift script's legacy --specs report retires with its tier (spec-one-chain-per-station CHNSTN-CAP-11)
- Epic 77: Every dispatch session opens on the shared codegraph index (spec-pyforge-marshal MARSHL-CAP-282)
- Epic 78: A landing unions append-only memlogs instead of refusing (spec-pyforge-marshal MARSHL-CAP-283)
- Epic 79: A landing leaves nothing for the operator to finish (spec-pyforge-marshal MARSHL-CAP-229, MARSHL-CAP-277, MARSHL-CAP-261 (a))
- Epic 80: A dispatch landing waits for its PR's checks (spec-pyforge-marshal MARSHL-CAP-284)
- Epic 81: A drain says why it dispatched nothing, and reads a park only where one is written
- Epic 82: Phase 2 of the deferral burn-down: marshal's critical and high deferrals
- Epic 83: Phase 2 landing defects: dispatch liveness, whole-tree checks, the landing heal and campaign holds
- Epic 84: Every harness's model list refreshes from its own live source (spec-pyforge-marshal MARSHL-CAP-285)
- Epic 85: A verification refusal goes back to the session that wrote the change (spec-pyforge-marshal MARSHL-CAP-286)
- Epic 87: Preserved work is a protected tag, and no cleanup destroys it (spec-pyforge-marshal MARSHL-CAP-287)
- Epic 88: Marshal's commits stage every tracked path they name
- Epic 89: A story lands only when its spec says the work is finished and its review did not fail
- Epic 90: A dispatch run is complete only when its session has really ended
- Epic 91: A derived file lands only as its generator wrote it
- Epic 92: A dispatch run is live only while its session really runs in its worktree
- Epic 93: Recall reaches every live session (spec-pyforge-marshal MARSHL-CAP-288..MARSHL-CAP-291 ← spec-marshal-recall-in-the-loop CAP-1..4)
- Epic 94: A review entry is as new as the commit that wrote it
- Epic 95: Pre-verify ruff covers the platform and the portal packages
- Epic 96: A story spec says each frontmatter fact once
- Epic 97: A seed-adopted repo edits its own files and keeps an empty plan
- Epic 98: The local preflight judges marshal's tests the way CI does
- Epic 99: Seed check stops waiting on its probes one at a time
- Epic 100: A landing says which CI gates were paused when it merged (spec-pyforge-marshal MARSHL-CAP-292)
- Epic 101: A landing under the CI master switch names every gate it stopped
- Epic 102: A re-landing does not re-verify from scratch when only main moved
- Epic 103: Marshal's own MCP server starts, and preflight proves it
- Epic 104: Marshal's own render never blocks a loop-home refresh
- Epic 105: The marshal PRD's FR arrows name the capabilities the Spec carries
- Epic 106: The marshal PRD's remaining FR arrows name what realizes them
- Epic 107: A loop-home refresh keeps the Tier-3 feed on the tracked ledger's keys
- Epic 108: Every marshal requirement derives from a capability, and the harness carries the rule (spec-one-chain-per-station CHNSTN-CAP-5 amended; spec-pyforge-marshal MARSHL-CAP-297)
- Epic 109: Marshal's planning artifacts fit the one-chain shape (spec-one-chain-per-station CHNSTN-CAP-11)
- Epic 111: The archived marshal Dreams live in one archive home (spec-one-chain-per-station:CHNSTN-CAP-11)
- Epic 112: The absorbed marshal Spec folders live in one archive home (spec-one-chain-per-station:CHNSTN-CAP-11)
- Epic 113: The chain has a challenger — EGM goldfish reviewers behind six kill switches (CAP-298..CAP-303)
- Epic 118: The testing kit is a floor a second root can rebuild (spec-pyforge-testing-charter:TEST-CAP-6..spec-pyforge-testing-charter:TEST-CAP-7)
- Epic 117: The shared floor says what it is: the leaf's surface, its root seam and its guards (spec-pyforge-core:CORE-CAP-12..spec-pyforge-core:CORE-CAP-14)
- Epic 114: The marshal Spec says what is built: dated markers, live names and the public contract (spec-pyforge-marshal:MARSHL-CAP-304; Spec-truth chores under spec-one-chain-per-station:CHNSTN-CAP-6)
- Epic 116: Marshal's suite is an oracle off the monorepo, and the change closes on a reconciled Spec (spec-pyforge-marshal:MARSHL-CAP-305; relay of spec-pyforge-steward:STEWRD-CAP-175)
- Epic 119: A challenge run past its ceiling is checked without a race (spec-pyforge-marshal:MARSHL-CAP-298)
- Epic 120: The dispatch-verification fakes match a command by its words (spec-pyforge-marshal:MARSHL-CAP-170)
- Epic 121: Teardown, the front door and the required-check read fail closed (spec-pyforge-marshal:MARSHL-CAP-287, MARSHL-CAP-304, MARSHL-CAP-210)
- Epic 122: Marshal's verdict and seed take their exit codes from the declaration (spec-pyforge-steward:STEWRD-CAP-184, spec-pyforge-marshal:MARSHL-CAP-304)
- Epic 123: The citation detector reads station source (spec-one-chain-per-station:CHNSTN-CAP-9)
- Epic 124: Marshal's verbs take both spellings for JSON (spec-pyforge-steward:STEWRD-CAP-185)
- Epic 125: Marshal's loop-runner plugin is registered under marshal's name (spec-pyforge-unifying-strategy:UNIFY-CAP-18)
- Epic 126: Three open rows close (spec-pyforge-marshal MARSHL-CAP-13, MARSHL-CAP-305)
- Epic 127: The TEA generator links stories to tests without a pattern per pair (spec-pyforge-testing-charter:TEST-CAP-2)
- Epic 128: A landing unions appended team-memory hub lines (spec-pyforge-marshal MARSHL-CAP-283)
- Epic 129: The untriaged audit findings are sampled, and the legacy twins reviewed (spec-pyforge-marshal MARSHL-CAP-302, MARSHL-CAP-287)
- Epic 130: The sample's accepted marshal findings are fixed (spec-pyforge-marshal MARSHL-CAP-298)
- Epic 131: Marshal's skill citations are checked at their lines (no capability text moves)
- Epic 132: fleet_scan reads the deck family as it now is (spec-pyforge-marshal MARSHL-CAP-60 amended)
- Epic 133: The policy rule names the four layers the code folds (the Spec's policy-composition Constraint amended)
- Epic 134: The deferral burn-down closes what is done and fixes what is small
- Epic 135: An unattended dispatch waits for a live-verified hook (spec-pyforge-marshal MARSHL-CAP-306)
- Epic 138: Marshal reads a Deps field through one grammar (spec-pyforge-marshal MARSHL-CAP-187 and MARSHL-CAP-152; no capability text moves)
- Epic 137: Dispatch reads the Cursor hook record through the repo overlay (spec-pyforge-marshal MARSHL-CAP-306)
- Epic 136: Loop homes resolve in one place, Antigravity and Codex get dispatch profiles, and a loop home lives with the tracked skill links and .mcp.json (spec-pyforge-core:CORE-CAP-15; spec-pyforge-marshal:MARSHL-CAP-306, MARSHL-CAP-6 and MARSHL-CAP-133 amended)
- Epic 139: Marshal runs on the ticket tree (spec-pyforge-core:CORE-CAP-16 and spec-pyforge-core:CORE-CAP-17; spec-pyforge-marshal:MARSHL-CAP-307 to spec-pyforge-marshal:MARSHL-CAP-312, and spec-pyforge-marshal:MARSHL-CAP-6, MARSHL-CAP-8, MARSHL-CAP-39, MARSHL-CAP-60, MARSHL-CAP-104, MARSHL-CAP-159, MARSHL-CAP-169, MARSHL-CAP-178, MARSHL-CAP-179, MARSHL-CAP-201, MARSHL-CAP-229, MARSHL-CAP-230, MARSHL-CAP-278, MARSHL-CAP-298 and MARSHL-CAP-303 amended, and spec-pyforge-marshal:MARSHL-CAP-102, MARSHL-CAP-103, MARSHL-CAP-105 and MARSHL-CAP-106 retiring through Story 139.22; spec-pyforge-testing-charter:TEST-CAP-8, and spec-pyforge-testing-charter:TEST-CAP-2 amended)
- Epic 140: Marshal's converted history passes v7's rules (spec-pyforge-steward:STEWRD-CAP-200)
- Epic 141: Marshal dispatches builds to bmad-agent-dev (MARSHL-CAP-313)
- Epic 142: Marshal reads the file a v7.3.0 build writes (MARSHL-CAP-314)
- Epic 143: `marshal seed` lays the knowledge-pack pattern (MARSHL-CAP-315)
- Epic 144: The EGM knowledge base reviews a 7.3 planning set (MARSHL-CAP-316)
- Epic 145: Marshal lands parallel branches cleanly (MARSHL-CAP-318)
- Epic 146: Marshal dispatches independent Stories together (MARSHL-CAP-319)
- Epic 147: Marshal reviews by risk and speeds up builds (MARSHL-CAP-320)

### Low-risk epics

- Epic 11: Derive, Migrate & Update
- Epic 24: Liveness is one command
- Epic 25: Aligned to the installed BMAD era
- Epic 28: Token economy — the loop reads less, says less, and re-learns nothing
- Epic 30: Aligned to BMAD 6.12 — the second era round
- Epic 32: The operating model matches its own instruments
- Epic 36: The library catalog can't see a station's own build manifest
- Epic 38: bmad-loop cannot dispatch a story whose dependency is still ahead of it (spec-bmad-loop-forward-dependency-blindness CAP-1..4)
- Epic 46: The session path — one substrate, silent saves, every harness (spec-marshal-token-economy CAP-19..24)
- Epic 69: The switch script runs where it is documented to run (spec-pyforge-marshal MARSHL-CAP-278)
- Epic 86: Phase 3 of the deferral burn-down: marshal's ruled fixes
- Epic 115: Marshal's roots, forge and station reach come from their seams, and its guards can fire (fixes under CAP-13, CAP-23, CAP-208, CAP-227, CAP-229 and CAP-261)

## Test Inventory

| Relative path | Level | Linked stories |
|---------------|-------|----------------|
| `src/shared/packages/pyforge-marshal/tests/integration/test_cli_contract.py` | integration | none observed |
| `src/shared/packages/pyforge-marshal/tests/integration/test_dispatch_structure_graph_real.py` | integration | none observed |
| `src/shared/packages/pyforge-marshal/tests/integration/test_dispatch_worktree_project_root.py` | integration | none observed |
| `src/shared/packages/pyforge-marshal/tests/integration/test_idempotence_harness.py` | integration | none observed |
| `src/shared/packages/pyforge-marshal/tests/integration/test_init_worktree.py` | integration | 136.4, 136.5, 139.21, 140.3 |
| `src/shared/packages/pyforge-marshal/tests/integration/test_local_recipes_empty_plan.py` | integration | 116.1 |
| `src/shared/packages/pyforge-marshal/tests/integration/test_login_pkce_live_keycloak.py` | integration | none observed |
| `src/shared/packages/pyforge-marshal/tests/integration/test_performance_gates.py` | integration | none observed |
| `src/shared/packages/pyforge-marshal/tests/integration/test_seed_egress_counter.py` | integration | none observed |
| `src/shared/packages/pyforge-marshal/tests/meta/test_27_2_portal_loop_homes.py` | meta | 27.2 |
| `src/shared/packages/pyforge-marshal/tests/meta/test_accept_writes_only_through_the_state_store.py` | meta | none observed |
| `src/shared/packages/pyforge-marshal/tests/meta/test_ad11_write_boundary.py` | meta | 136.2, 136.5 |
| `src/shared/packages/pyforge-marshal/tests/meta/test_ad19_no_adapter_branch.py` | meta | none observed |
| `src/shared/packages/pyforge-marshal/tests/meta/test_ad23_inline_key_format_guard.py` | meta | none observed |
| `src/shared/packages/pyforge-marshal/tests/meta/test_ad26_seed_field_access_guard.py` | meta | none observed |
| `src/shared/packages/pyforge-marshal/tests/meta/test_ad31_conformance_check_can_genuinely_fail.py` | meta | none observed |
| `src/shared/packages/pyforge-marshal/tests/meta/test_ad34_egress_registry_completeness.py` | meta | 139.22 |
| `src/shared/packages/pyforge-marshal/tests/meta/test_ad36_projection_mechanism_table.py` | meta | none observed |
| `src/shared/packages/pyforge-marshal/tests/meta/test_ad39_envelope_consistency.py` | meta | none observed |
| `src/shared/packages/pyforge-marshal/tests/meta/test_ad3_ad4_import_linter.py` | meta | none observed |
| `src/shared/packages/pyforge-marshal/tests/meta/test_ad51_no_typer_rich.py` | meta | none observed |
| `src/shared/packages/pyforge-marshal/tests/meta/test_ad65_default_template_never_remote.py` | meta | none observed |
| `src/shared/packages/pyforge-marshal/tests/meta/test_ad65_lean_env_conda_forge.py` | meta | none observed |
| `src/shared/packages/pyforge-marshal/tests/meta/test_ad65_no_network_stack_imports.py` | meta | none observed |
| `src/shared/packages/pyforge-marshal/tests/meta/test_ad7_verdict_sole_ownership.py` | meta | 115.3 |
| `src/shared/packages/pyforge-marshal/tests/meta/test_ad9_supervisor_no_control_channel.py` | meta | none observed |
| `src/shared/packages/pyforge-marshal/tests/meta/test_branch_added_text.py` | meta | none observed |
| `src/shared/packages/pyforge-marshal/tests/meta/test_build_skill_callers.py` | meta | none observed |
| `src/shared/packages/pyforge-marshal/tests/meta/test_build_skill_callers_live.py` | meta | none observed |
| `src/shared/packages/pyforge-marshal/tests/meta/test_cap8_compression_ladder_seam.py` | meta | none observed |
| `src/shared/packages/pyforge-marshal/tests/meta/test_cli_tool_parity.py` | meta | none observed |
| `src/shared/packages/pyforge-marshal/tests/meta/test_commit_text_is_redacted_at_every_call_site.py` | meta | none observed |
| `src/shared/packages/pyforge-marshal/tests/meta/test_deps_parsers_agree_on_the_fleets_epics.py` | meta | 138.1 |
| `src/shared/packages/pyforge-marshal/tests/meta/test_derived_context_skill_contract.py` | meta | 116.1, 139.9 |
| `src/shared/packages/pyforge-marshal/tests/meta/test_dispatch_supervisor_main_coverage_floor.py` | meta | none observed |
| `src/shared/packages/pyforge-marshal/tests/meta/test_engine_version_range_sync.py` | meta | none observed |
| `src/shared/packages/pyforge-marshal/tests/meta/test_finding_remedy_reference_sync.py` | meta | none observed |
| `src/shared/packages/pyforge-marshal/tests/meta/test_flag_mandate_overrides.py` | meta | none observed |
| `src/shared/packages/pyforge-marshal/tests/meta/test_fleet_picture_attention_dispatch_refused.py` | meta | 140.3 |
| `src/shared/packages/pyforge-marshal/tests/meta/test_fleet_picture_landing_findings.py` | meta | none observed |
| `src/shared/packages/pyforge-marshal/tests/meta/test_fleet_picture_missing_spec.py` | meta | none observed |
| `src/shared/packages/pyforge-marshal/tests/meta/test_fleet_picture_stale_dispatch.py` | meta | none observed |
| `src/shared/packages/pyforge-marshal/tests/meta/test_fleet_picture_stranded_work.py` | meta | none observed |
| `src/shared/packages/pyforge-marshal/tests/meta/test_followup_review_carried.py` | meta | none observed |
| `src/shared/packages/pyforge-marshal/tests/meta/test_gate_record_write_path.py` | meta | none observed |
| `src/shared/packages/pyforge-marshal/tests/meta/test_harness_profiles_live_verified.py` | meta | 137.1 |
| `src/shared/packages/pyforge-marshal/tests/meta/test_kit_artifacts_ignored_not_the_tracked_skills.py` | meta | none observed |
| `src/shared/packages/pyforge-marshal/tests/meta/test_landing_path_names_no_feed_or_ledger.py` | meta | 139.22, 139.26 |
| `src/shared/packages/pyforge-marshal/tests/meta/test_local_branch_refs_are_full_refnames.py` | meta | none observed |
| `src/shared/packages/pyforge-marshal/tests/meta/test_loop_state_contract.py` | meta | none observed |
| `src/shared/packages/pyforge-marshal/tests/meta/test_manifest_sync.py` | meta | none observed |
| `src/shared/packages/pyforge-marshal/tests/meta/test_mcp_server_registers_every_tool_spec.py` | meta | 115.3 |
| `src/shared/packages/pyforge-marshal/tests/meta/test_no_doctor_internals_import.py` | meta | 115.2 |
| `src/shared/packages/pyforge-marshal/tests/meta/test_no_engine_or_scribe_internals_import.py` | meta | none observed |
| `src/shared/packages/pyforge-marshal/tests/meta/test_no_hardcoded_forge_repo.py` | meta | 115.4 |
| `src/shared/packages/pyforge-marshal/tests/meta/test_no_loop_home_run_state_read.py` | meta | 115.1 |
| `src/shared/packages/pyforge-marshal/tests/meta/test_no_loop_home_run_state_read_doctor_live_tree.py` | meta | 115.1 |
| `src/shared/packages/pyforge-marshal/tests/meta/test_no_module_keys_on_the_harness_skill_folder.py` | meta | none observed |
| `src/shared/packages/pyforge-marshal/tests/meta/test_no_steward_internals_import.py` | meta | none observed |
| `src/shared/packages/pyforge-marshal/tests/meta/test_p01_write_primitives_only_in_fs.py` | meta | none observed |
| `src/shared/packages/pyforge-marshal/tests/meta/test_p02_copier_sole_ownership.py` | meta | none observed |
| `src/shared/packages/pyforge-marshal/tests/meta/test_p03_detect_is_pure.py` | meta | none observed |
| `src/shared/packages/pyforge-marshal/tests/meta/test_p07_no_hash_comparison_in_apply.py` | meta | none observed |
| `src/shared/packages/pyforge-marshal/tests/meta/test_planning_graph_skill_contract.py` | meta | 116.1, 139.9 |
| `src/shared/packages/pyforge-marshal/tests/meta/test_policy_globs_follow_the_store.py` | meta | none observed |
| `src/shared/packages/pyforge-marshal/tests/meta/test_probe_json_contract.py` | meta | 1.13 |
| `src/shared/packages/pyforge-marshal/tests/meta/test_public_contract.py` | meta | 114.3 |
| `src/shared/packages/pyforge-marshal/tests/meta/test_publisher_single_importer.py` | meta | none observed |
| `src/shared/packages/pyforge-marshal/tests/meta/test_regions_no_manifest_import.py` | meta | none observed |
| `src/shared/packages/pyforge-marshal/tests/meta/test_remote_refs_are_full_refnames.py` | meta | none observed |
| `src/shared/packages/pyforge-marshal/tests/meta/test_rendered_policy_untracked.py` | meta | none observed |
| `src/shared/packages/pyforge-marshal/tests/meta/test_sc08_never_write_update_proof.py` | meta | none observed |
| `src/shared/packages/pyforge-marshal/tests/meta/test_seed_accept_remedy_surfaces.py` | meta | none observed |
| `src/shared/packages/pyforge-marshal/tests/meta/test_seed_layer_import_rules.py` | meta | none observed |
| `src/shared/packages/pyforge-marshal/tests/meta/test_seed_manifest_scope_invariants.py` | meta | none observed |
| `src/shared/packages/pyforge-marshal/tests/meta/test_seed_no_bare_exception.py` | meta | none observed |
| `src/shared/packages/pyforge-marshal/tests/meta/test_skf_domain_skill.py` | meta | 139.20 |
| `src/shared/packages/pyforge-marshal/tests/meta/test_skill_follows_the_v7_store.py` | meta | 139.20 |
| `src/shared/packages/pyforge-marshal/tests/meta/test_skill_projection_manifest_untracked.py` | meta | none observed |
| `src/shared/packages/pyforge-marshal/tests/meta/test_spec_names_live_paths.py` | meta | 114.2, 126.1, 140.1 |
| `src/shared/packages/pyforge-marshal/tests/meta/test_spec_surface_stamp.py` | meta | none observed |
| `src/shared/packages/pyforge-marshal/tests/meta/test_sprintstatus_stays_in_the_harness_seam.py` | meta | none observed |
| `src/shared/packages/pyforge-marshal/tests/meta/test_station_persona.py` | meta | 139.20 |
| `src/shared/packages/pyforge-marshal/tests/meta/test_supervisor_run_path_agreement.py` | meta | none observed |
| `src/shared/packages/pyforge-marshal/tests/meta/test_tea_architecture_drift.py` | meta | 139.16 |
| `src/shared/packages/pyforge-marshal/tests/meta/test_tea_architecture_generator.py` | meta | 127.1, 139.16 |
| `src/shared/packages/pyforge-marshal/tests/meta/test_ticket_mark_done_has_one_caller.py` | meta | none observed |
| `src/shared/packages/pyforge-marshal/tests/meta/test_ticket_status_literals_stay_in_the_table.py` | meta | 139.22, 139.25, 139.26 |
| `src/shared/packages/pyforge-marshal/tests/meta/test_tool_surface_coverage.py` | meta | none observed |
| `src/shared/packages/pyforge-marshal/tests/meta/test_tree_read_guard.py` | meta | 116.4 |
| `src/shared/packages/pyforge-marshal/tests/meta/test_verdict_reads_the_exit_declaration.py` | meta | 122.1 |
| `src/shared/packages/pyforge-marshal/tests/meta/test_wire_store_ignored_not_the_seed_namespace.py` | meta | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_adapters_cli.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_bmad_loop_status_vocabulary.py` | unit | 116.1, 139.11 |
| `src/shared/packages/pyforge-marshal/tests/unit/test_bmad_loop_status_vocabulary_live_tree.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_build_session_rules_render.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_challenge_core.py` | unit | 130.1, 139.12 |
| `src/shared/packages/pyforge-marshal/tests/unit/test_challenge_harness.py` | unit | 139.12 |
| `src/shared/packages/pyforge-marshal/tests/unit/test_check.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_checkout_root.py` | unit | 115.1 |
| `src/shared/packages/pyforge-marshal/tests/unit/test_checkpoint_cli.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_cli.py` | unit | 1.13, 121.1, 139.25, 139.29 |
| `src/shared/packages/pyforge-marshal/tests/unit/test_cli_benchmark.py` | unit | 139.13 |
| `src/shared/packages/pyforge-marshal/tests/unit/test_cli_context.py` | unit | 139.13 |
| `src/shared/packages/pyforge-marshal/tests/unit/test_cli_context_bootstrap.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_cli_context_retrieve.py` | unit | 139.13 |
| `src/shared/packages/pyforge-marshal/tests/unit/test_clock_system.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_conformance.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_conformance_schema.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_context.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_context_bundle.py` | unit | 139.13 |
| `src/shared/packages/pyforge-marshal/tests/unit/test_cursor_launch_config.py` | unit | 139.22 |
| `src/shared/packages/pyforge-marshal/tests/unit/test_deferral_batch_2026_11_29.py` | unit | 139.25 |
| `src/shared/packages/pyforge-marshal/tests/unit/test_deferred_work.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_deploy.py` | unit | 136.7, 139.25 |
| `src/shared/packages/pyforge-marshal/tests/unit/test_deploy_renderers.py` | unit | 139.25 |
| `src/shared/packages/pyforge-marshal/tests/unit/test_deps_parsers_agree.py` | unit | 138.1, 139.26 |
| `src/shared/packages/pyforge-marshal/tests/unit/test_derived_context.py` | unit | 139.13 |
| `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch.py` | unit | 116.1, 136.2, 139.26, 140.3 |
| `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_binds_to_the_proof_table.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_binds_to_the_proof_table_live_tree.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_cap4_verification_reporting.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_cfe_commit.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_cfe_commit_live_tree.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_completion.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_environment_yaml.py` | unit | 120.1 |
| `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_flag_gate.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_fleet.py` | unit | 139.26 |
| `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_harness_done.py` | unit | 140.3 |
| `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_hotfix.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_judges_the_file_the_supervisor_reads_live_tree.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_land_finalize.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_land_finalize_marks_the_plan_live_tree.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_land_heal.py` | unit | 128.1, 139.22 |
| `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_land_heal_live_tree.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_land_marks_the_plan.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_land_marks_the_plan_live_tree.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_land_only_spec_gate_89_1.py` | unit | 89.1 |
| `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_land_ticket_refusals.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_landing.py` | unit | 115.2 |
| `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_landing_live_tree.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_live_tree.py` | unit | 116.1 |
| `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_output_layer.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_prelaunch.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_preserve_tag.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_project_root.py` | unit | 140.3 |
| `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_push.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_re_preflight.py` | unit | 139.28 |
| `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_reads_a_blocked_reason_by_its_file_live_tree.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_reads_the_v7_3_0_result_file.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_recall.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_refuses_a_v7_story_with_no_flag_key_live_tree.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_retry.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_retry_83_10.py` | unit | 83.10 |
| `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_reverify.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_ruff_format.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_ruff_format_trees.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_runs_one_ticket.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_session_alive.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_spec_frontmatter.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_stale_worktree.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_station_guard.py` | unit | 139.28 |
| `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_stop_retry.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_structure_graph.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_supervisor_blocked_halt.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_supervisor_finalize.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_supervisor_main_loop.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_supervisor_spec_block.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_supervisor_state.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_supervisor_verify_fix.py` | unit | 115.2 |
| `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_survival.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_verification.py` | unit | 116.1 |
| `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_verification_live_tree.py` | unit | 116.1, 120.1 |
| `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_verify_commands.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_verify_fix.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_verify_fix_live_tree.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_verify_merge_tree.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_wave_status.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_doctor_cli_adapter.py` | unit | 115.2 |
| `src/shared/packages/pyforge-marshal/tests/unit/test_drain_plan.py` | unit | 139.26, 139.27, 139.28 |
| `src/shared/packages/pyforge-marshal/tests/unit/test_drain_reads_the_ticket_tree.py` | unit | 139.28 |
| `src/shared/packages/pyforge-marshal/tests/unit/test_durability.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_egress.py` | unit | 139.22 |
| `src/shared/packages/pyforge-marshal/tests/unit/test_engine_preserve.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_factory_challenge.py` | unit | 119.1, 139.12 |
| `src/shared/packages/pyforge-marshal/tests/unit/test_factory_challenge_live_tree.py` | unit | 139.12 |
| `src/shared/packages/pyforge-marshal/tests/unit/test_findings.py` | unit | 139.11, 139.25 |
| `src/shared/packages/pyforge-marshal/tests/unit/test_fold.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_forge_gh.py` | unit | 121.1 |
| `src/shared/packages/pyforge-marshal/tests/unit/test_forge_root.py` | unit | 115.4 |
| `src/shared/packages/pyforge-marshal/tests/unit/test_fs_local.py` | unit | 136.7 |
| `src/shared/packages/pyforge-marshal/tests/unit/test_gate.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_gate_record.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_harness_bmadbuild.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_harness_bmadloop_engine_liveness.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_harness_bmadloop_launch.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_harness_bmadloop_preflight.py` | unit | 1.13, 140.3 |
| `src/shared/packages/pyforge-marshal/tests/unit/test_harness_bmadloop_probe.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_harness_bmadloop_recall.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_harness_bmadloop_run_status_snapshot.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_harness_bmadloop_run_terminal_verdict.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_harness_bmadloop_smoke.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_harness_bmadloop_stop_resume.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_harness_bmadloop_usage_snapshot.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_harness_bmadloop_wire.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_harness_hook_live_verified.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_harness_policy_render.py` | unit | 116.1, 139.8 |
| `src/shared/packages/pyforge-marshal/tests/unit/test_harness_policy_render_live_tree.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_harness_profile.py` | unit | 136.2, 136.3, 136.6 |
| `src/shared/packages/pyforge-marshal/tests/unit/test_harness_profile_antigravity.py` | unit | 136.2 |
| `src/shared/packages/pyforge-marshal/tests/unit/test_hook_listing.py` | unit | 136.2 |
| `src/shared/packages/pyforge-marshal/tests/unit/test_identity.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_index_freshness.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_init.py` | unit | 1.13, 136.8 |
| `src/shared/packages/pyforge-marshal/tests/unit/test_init_loop_home_root.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_init_teardown_preserve.py` | unit | 121.1 |
| `src/shared/packages/pyforge-marshal/tests/unit/test_intent_gap_preserve.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_journal.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_land.py` | unit | 139.25 |
| `src/shared/packages/pyforge-marshal/tests/unit/test_land_gate_reads_earlier_plans_live_tree.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_land_gate_reads_markdown.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_landing.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_landing_checks.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_landing_ci_pauses.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_landing_ci_pauses_live_tree.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_landing_evidence_conformance.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_layer_savings_sources.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_local_branch_refs.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_login.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_loop_homes_parked.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_loop_run.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_loop_run_live_tree.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_loop_runner_hook.py` | unit | 125.1 |
| `src/shared/packages/pyforge-marshal/tests/unit/test_marshal_recall_plugin.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_mcp_registration.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_mcp_story_103.py` | unit | 115.3 |
| `src/shared/packages/pyforge-marshal/tests/unit/test_mcp_tools.py` | unit | 115.3 |
| `src/shared/packages/pyforge-marshal/tests/unit/test_mint_story.py` | unit | 139.30 |
| `src/shared/packages/pyforge-marshal/tests/unit/test_model.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_model_cost.py` | unit | 116.1 |
| `src/shared/packages/pyforge-marshal/tests/unit/test_model_cost_live_tree.py` | unit | 116.1 |
| `src/shared/packages/pyforge-marshal/tests/unit/test_model_list_cli_transport.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_model_list_http.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_model_list_live_adapter.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_model_list_refresh.py` | unit | 140.3 |
| `src/shared/packages/pyforge-marshal/tests/unit/test_needs_holds_a_ticket.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_notify_file_desktop.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_observer_mux.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_oidc_pkce.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_pkce.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_planning_graph.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_planning_verb_is_gone.py` | unit | 139.22 |
| `src/shared/packages/pyforge-marshal/tests/unit/test_policy.py` | unit | 116.1, 139.8, 139.25 |
| `src/shared/packages/pyforge-marshal/tests/unit/test_policy_home.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_policy_home_live_tree.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_policy_live_tree.py` | unit | 116.1 |
| `src/shared/packages/pyforge-marshal/tests/unit/test_preserve_cli.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_promote_sprint_status_regressions.py` | unit | 136.7 |
| `src/shared/packages/pyforge-marshal/tests/unit/test_promote_sprint_status_regressions_live_tree.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_promotion.py` | unit | 139.11, 139.25 |
| `src/shared/packages/pyforge-marshal/tests/unit/test_protected_refs.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_published_plane.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_publisher.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_recall_feedback.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_refresh.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_refs.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_repo_root.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_repo_root_live_tree.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_retire.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_retrofit_flags.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_savings_telemetry.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_scope.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_scribe_cli.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_seed_apply_run.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_seed_cli_seed_adopt.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_seed_cli_seed_check.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_seed_cli_seed_init.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_seed_cli_seed_update.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_seed_derive_adapters.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_seed_derive_projects_index.py` | unit | 139.17 |
| `src/shared/packages/pyforge-marshal/tests/unit/test_seed_detect_findings.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_seed_detect_hashes.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_seed_detect_inventory.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_seed_detect_optout.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_seed_detect_referenced_deps.py` | unit | 140.3 |
| `src/shared/packages/pyforge-marshal/tests/unit/test_seed_engine_copier.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_seed_errors.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_seed_exit_codes_at_main.py` | unit | 115.3 |
| `src/shared/packages/pyforge-marshal/tests/unit/test_seed_fs.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_seed_integration_adopt_prd_j2.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_seed_kit.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_seed_migrate_registry.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_seed_model_artifact.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_seed_model_follows_the_v7_store.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_seed_model_manifest.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_seed_model_version.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_seed_plan_build.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_seed_plan_types.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_seed_regions_apply.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_seed_regions_markers.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_seed_regions_parse.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_seed_scaffold.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_seed_state_acceptances.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_seed_state_follows_the_v7_store_live_tree.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_seed_state_store.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_seed_templates_manifest.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_seed_verbs_accept.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_seed_verbs_adopt.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_seed_verbs_check.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_seed_verbs_explain.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_seed_verbs_init.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_seed_verbs_preconditions.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_seed_verbs_region_opt_out.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_seed_verbs_skips.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_seed_verbs_update.py` | unit | 140.3 |
| `src/shared/packages/pyforge-marshal/tests/unit/test_seed_verbs_version.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_session_group_psutil.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_skill_projection.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_spec_binding.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_spec_deps.py` | unit | 140.3 |
| `src/shared/packages/pyforge-marshal/tests/unit/test_spec_difficulty.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_spec_low_risk.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_spec_surface.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_status.py` | unit | 139.18, 139.25, 140.3 |
| `src/shared/packages/pyforge-marshal/tests/unit/test_status_landing_superseded.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_status_live_tree.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_structure_graph_benchmark_live_tree.py` | unit | 139.13 |
| `src/shared/packages/pyforge-marshal/tests/unit/test_structure_graph_dispatch_benchmark.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_substrate.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_substrate_store.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_supervise.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_supervisor.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_teardown_preserve.py` | unit | 121.1 |
| `src/shared/packages/pyforge-marshal/tests/unit/test_testing_kit_reexport.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_ticket_dispatch_readers.py` | unit | 139.28, 140.3 |
| `src/shared/packages/pyforge-marshal/tests/unit/test_ticket_feed.py` | unit | 140.3 |
| `src/shared/packages/pyforge-marshal/tests/unit/test_ticket_status.py` | unit | 139.11 |
| `src/shared/packages/pyforge-marshal/tests/unit/test_tier_routing.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_token_economy_benchmark.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_upstream.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_upstream_cli.py` | unit | 116.1 |
| `src/shared/packages/pyforge-marshal/tests/unit/test_upstream_cli_live_tree.py` | unit | 116.1 |
| `src/shared/packages/pyforge-marshal/tests/unit/test_v6_switch_launcher_absent_live_tree.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_vcs_git.py` | unit | 139.26 |
| `src/shared/packages/pyforge-marshal/tests/unit/test_vcs_git_commit_onto_remote_tip.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_vcs_git_merged_check_objects.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_verdict.py` | unit | 126.1 |
| `src/shared/packages/pyforge-marshal/tests/unit/test_verify_scope.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_watch.py` | unit | 115.1, 139.18 |
| `src/shared/packages/pyforge-marshal/tests/unit/test_wave_scheduler.py` | unit | none observed |
| `src/shared/packages/pyforge-marshal/tests/unit/test_workspace_trust.py` | unit | 136.2, 136.3 |
| `src/shared/packages/pyforge-marshal/tests/unit/test_worktree_checkpoint.py` | unit | none observed |

## Story Coverage Matrix

| Story | Title | Linked test files |
|-------|-------|-------------------|
| 1.1 | Package spine, verdict lattice, findings registry, and the meta-tests that en... | none observed |
| 1.2 | Story identity, merge-subject rendering, and feed completeness | none observed |
| 1.3 | Layered policy composition with provenance and validation | none observed |
| 1.4 | Provision a loop home | none observed |
| 1.5 | Single-sourced Tier-3 store via backlink | none observed |
| 1.6 | Isolation verification and home enumeration | none observed |
| 1.7 | Preflight, adapter config seeding, and first-run acknowledgement | none observed |
| 1.8 | Teardown that refuses to destroy work | none observed |
| 1.9 | Packaging, distribution, and version reporting | none observed |
| 1.10 | Render the harness policy from the canonical EffectivePolicy | none observed |
| 1.11 | A loop agent cannot mutate repo-wide git state *(added 2026-08-09 — FR-178)* | none observed |
| 1.12 | A stale loop home cannot be spun *(added 2026-08-09 — FR-180)* | none observed |
| 1.13 | Marshal admits bmad-loop 0.13 and caps the harness below 0.14 | `src/shared/packages/pyforge-marshal/tests/meta/test_probe_json_contract.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_cli.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_harness_bmadloop_preflight.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_init.py` |
| 2.1 | Standalone verify-command runner, project-scoped | none observed |
| 2.2 | Verdict aggregation that never false-greens | none observed |
| 2.3 | Frozen-surface scope check, narrowing only | none observed |
| 2.4 | Doc-only story classification | none observed |
| 2.5 | Gate mode ladder with autonomy labels | none observed |
| 2.6 | Gate evidence record with redaction at egress | none observed |
| 2.7 | A gate binds to the spec's Success signal *(added 2026-08-01 — FR-64 / AD-49)* | none observed |
| 2.8 | A low-risk story's review runs lighter, never absent *(added 2026-08-11 — FR-... | none observed |
| 3.1 | Run identity and the journal writer | none observed |
| 3.2 | The journal fold — one producer for accumulating run state | none observed |
| 3.3 | Detached launch with scoped story selection | none observed |
| 3.4 | Supervisor process lifecycle | none observed |
| 3.5 | Idle-strand detection | none observed |
| 3.6 | Budget ceilings and the heaviest-story advisory | none observed |
| 3.7 | Escalation, deferral, and resume | none observed |
| 3.8 | Stage-bound durability, and fleet-launch wiring *(added 2026-08-01 — FR-61 / ... | none observed |
| 3.9 | A retired story branch is not a push failure | none observed |
| 3.10 | Unpushed work is measured by tip, never by name | none observed |
| 3.11 | A story's declared difficulty actually picks its model *(added 2026-08-11 — F... | none observed |
| 3.12 | A struggling retry runs under a stronger model *(added 2026-08-11 — FR-183)* | none observed |
| 3.13 | The parallel-fan-out clamp is surfaced, not silent *(added 2026-08-11 — FR-184)* | none observed |
| 4.1 | Story-spec promotion with a durability predicate | none observed |
| 4.2 | Teardown reachability and spec-recovery assistance | none observed |
| 4.3 | Merge-subject conformance and review-cap landing | none observed |
| 4.4 | Batch pull request with hygiene preflight | none observed |
| 4.5 | Feed refresh with truth partitioned by domain | none observed |
| 4.6 | Deploy idempotence and reconciliation of open intents | none observed |
| 4.7 | Landing rules as declared policy *(added 2026-08-01 — FR-59 / CAP-9)* | none observed |
| 4.8 | `marshal land` — the last mile lands itself *(added 2026-08-01 — FR-60 / CAP-9)* | none observed |
| 4.9 | Derived surfaces regenerate on main; the shared store takes a lock *(added 20... | none observed |
| 4.10 | Fleet-wide branch retirement *(added 2026-08-01 — FR-63 / AD-47)* | none observed |
| 4.11 | `marshal land` refuses while a run is in flight *(added 2026-08-09 — FR-172)* | none observed |
| 4.12 | A landing leaves the loop home current with `main` *(added 2026-08-09 — FR-173)* | none observed |
| 4.13 | The loop's deferred work reaches the tracked ledger *(added 2026-08-09 — FR-1... | none observed |
| 4.14 | The failed-story safety net is reported *(added 2026-08-09 — FR-176)* | none observed |
| 4.15 | One pusher, not two *(added 2026-08-09 — FR-177)* | none observed |
| 5.1 | Fleet view | none observed |
| 5.2 | Per-run detail | none observed |
| 5.3 | Escalation queue | none observed |
| 5.4 | Ledger-vs-git reconciliation and the versioned status contract | none observed |
| 5.5 | Durability as a reported fleet-status dimension *(added 2026-08-01 — FR-62 / ... | none observed |
| 5.6 | `marshal check` — the detector registry through the front door *(added 2026-0... | none observed |
| 5.7 | The board answers "how much is left" *(added 2026-08-09 — FR-179)* | none observed |
| 5.8 | A dead supervisor sidecar doesn't hide a live engine *(added 2026-08-11 — FR-... | none observed |
| 5.9 | A story finished by hand isn't invisible to the ledger *(added 2026-08-11 — F... | none observed |
| 5.10 | `marshal land` renders a detectable merge subject *(added 2026-08-12 — FR-187... | none observed |
| 5.11 | A harness-native terminal run reads as finished, not `unknown` *(added 2026-0... | none observed |
| 6.1 | Profile-driven adapter selection, project-scoped | none observed |
| 6.2 | Skill-tree projection | none observed |
| 6.3 | Projection drift detection that can actually fail | none observed |
| 6.4 | Adapter probe with a machine-scoped record | none observed |
| 6.5 | Conformance smoke in an ephemeral home | none observed |
| 6.6 | The conformance matrix | none observed |
| 6.7 | Entry-file family drift check, detect-only | none observed |
| 6.8 | Upstream contribution register | none observed |
| 6.9 | Tool-surface rendering and preflight probe *(added 2026-08-01 — AD-43 / the Q... | none observed |
| 7.1 | The seed module tree inside pyforge-marshal | none observed |
| 7.2 | Error taxonomy and exit codes | none observed |
| 7.3 | The `fs` write primitive and the never-write guard | none observed |
| 7.4 | Manifest schema, loader, and model-version ranges | none observed |
| 7.5 | The V1 extraction manifest (the model, as data) | none observed |
| 7.6 | Spike-0 — Copier API fit (CRITICAL GATE) | none observed |
| 8.1 | Marker grammar and the per-format registry | none observed |
| 8.2 | Region parser — span discovery, nesting rejection, fence awareness | none observed |
| 8.3 | Span substitution — the update primitive | none observed |
| 8.4 | Anchor resolution and region insertion | none observed |
| 8.5 | Marker deletion as a sanctioned opt-out | none observed |
| 9.1 | Findings model — severity, types, remedies | none observed |
| 9.2 | Repo inventory walker and artifact classification | none observed |
| 9.3 | Content hashing for managed files and regions | none observed |
| 9.4 | Legacy convention detection | none observed |
| 9.5 | Manifest coverage check | none observed |
| 9.6 | Plan and Action types, repo fingerprint, and the plan builder | none observed |
| 10.1 | Copier engine wrapper — the single seam | none observed |
| 10.2 | State schema and the atomic store | none observed |
| 10.3 | The apply runner — transactional, guarded | none observed |
| 10.4 | Preconditions, refusals, and skips | none observed |
| 10.5 | `marshal seed check` | none observed |
| 10.6 | `marshal seed adopt` | none observed |
| 10.7 | `marshal seed init` | none observed |
| 10.8 | Manifest-declared writable artifacts are exempt from their own never-write co... | none observed |
| 11.1 | Neutral contract and agent-adapter fan-out | none observed |
| 11.2 | `PROJECTS.md` index and artifact-symlink derivation | none observed |
| 11.3 | Migration registry and runner | none observed |
| 11.4 | `marshal seed update` — two-phase | none observed |
| 11.5 | Referenced-dependency verification and Doctor delegation | none observed |
| 11.6 | `marshal seed explain` and `marshal seed version` | none observed |
| 12.1 | Full pixi wiring, distribution, and repo-gate compliance | none observed |
| 12.2 | The `local-recipes` empty-plan oracle (CRITICAL) | none observed |
| 12.3 | Offline operation and the egress counter | none observed |
| 12.4 | Pattern meta-tests and the never-write proof | none observed |
| 12.5 | CLI contract, idempotence harness, and performance gates | none observed |
| 12.6 | README, adoption guide, and the finding→remedy reference | none observed |
| 13.1 | A baseline can be stamped for one spec | none observed |
| 13.2 | A moved contract reconciles only the paths it names | none observed |
| 13.3 | The no-baseline, ungoverned and stale-allowlist findings are cleared | none observed |
| 13.4 | The 34 drift findings are reconciled or recorded | none observed |
| 13.5 | A Spec cannot declare a surface it has no contract for | none observed |
| 13.6 | The presumed set is worked down by measurement | none observed |
| 13.7 | The producer reconciles the surface it drifts *(added 2026-08-09 — FR-174)* | none observed |
| 14.1 | The leaf exists and is provably a leaf | none observed |
| 14.2 | Atomic write has one implementation | none observed |
| 14.3 | One lattice, one envelope, one exception root | none observed |
| 14.4 | The subprocess seam is reconciled and sole ownership is gated | none observed |
| 15.1 | One command refreshes the fleet's homes | none observed |
| 15.2 | Landing promotes the ledger, and staleness is its own check | none observed |
| 16.1 | One resolver, derived sources, loud failures | none observed |
| 17.1 | The detectors' remaining blind spots are fixture-pinned, with an incident log | none observed |
| 17.2 | The dreams hygiene mode exists | none observed |
| 17.3 | Chain-completeness audit mode reports layers | none observed |
| 17.4 | Orchestrated regeneration that cannot lose code status | none observed |
| 18.1 | Marshal's capabilities become named, typed tools | none observed |
| 18.2 | Parity and coverage are gated numbers | none observed |
| 19.1 | One generator produces every station's test architecture | none observed |
| 19.2 | The shared test-support kit | none observed |
| 19.3 | Coverage gates that name the module | none observed |
| 19.4 | Test architecture stays current as stories land | none observed |
| 19.5 | The testing kit's own suite runs in CI | none observed |
| 20.1 | Baseline-drift detector at the seam | none observed |
| 20.2 | Baseline-drift defers get loud | none observed |
| 20.3 | The gated upstream filing | none observed |
| 20.4 | Intent-gap attempts are preserved | none observed |
| 20.5 | Missing-preserve detector | none observed |
| 20.6 | The verify_scope primitive | none observed |
| 20.7 | Both guards hard-fail on drift | none observed |
| 20.8 | The landing-evidence grammar | none observed |
| 20.9 | Doctor consumes the grammar | none observed |
| 20.10 | Marshal consumes the grammar | none observed |
| 20.11 | Doctor's own adoption gap closes — the branch-name fallback and a loose last ... | none observed |
| 20.12 | fleet-picture names a stale primary checkout, not just stale loop homes | none observed |
| 21.1 | Chain-completeness audit mode extends layer-presence into full CAP-3 coverage | none observed |
| 21.2 | Orchestrated chain regeneration | none observed |
| 21.3 | Code-status preservation | none observed |
| 21.4 | Orphan detection with review-gated cleanup | none observed |
| 21.5 | Configurable per-project invocation | none observed |
| 22.1 | The dispatch verb launches one governed, isolated story session | none observed |
| 22.2 | Completion is judged from git and process facts, and a zombie is never redisp... | none observed |
| 22.3 | Verification is the product — no landing on a self-report | none observed |
| 22.4 | A verified story lands through the existing machinery, classified marshal-native | none observed |
| 22.5 | One story in flight per station; stations in parallel; overlap is loud | none observed |
| 22.6 | The dispatched run survives its operator, and its journal carries the timing ... | none observed |
| 22.7 | Fleet-wide drain is a marshal-orchestrated mode | none observed |
| 22.8 | The session harness is profile-driven across agent CLIs | none observed |
| 22.9 | A dispatch branch names its station | none observed |
| 22.10 | `branch_merged` requires real divergence, not just ancestry | none observed |
| 22.11 | Station-scoped drain and an explicit story sequence | none observed |
| 22.12 | A shared-surface diff also clears its own full suite, not just the station's ... | none observed |
| 22.13 | A landing sets the story's epics status to match the ledger | none observed |
| 22.14 | The cross-surface gate runs each touched surface's own check | none observed |
| 22.15 | A landing matches the epics status even when the spec is already done | none observed |
| 22.16 | A launch without the env on PATH never wastes a finished session | none observed |
| 22.17 | A land-only refusal names the gate that refused it | none observed |
| 22.18 | A landing heals a spec-surface baseline conflict by re-stamping on main's bas... | none observed |
| 22.19 | A landing unions the flag registry when two flag stories land in turn | none observed |
| 22.20 | A formatting-only change never reaches verification unnamed | none observed |
| 22.21 | A story that recommends a follow-up review lands with its row | none observed |
| 23.1 | Wall-clock fallback derivation from promoted-spec revision fields | none observed |
| 23.2 | Wall-clock is never blended with active-compute | none observed |
| 23.3 | The coverage caption partitions by true reason | none observed |
| 24.1 | Marshal gains the missing liveness primitive | none observed |
| 24.2 | The operator answer is one documented command | none observed |
| 24.3 | An UNSUPERVISED row has a cheap, documented double-check | none observed |
| 25.1 | Retired skill IDs are purged and guarded | none observed |
| 25.2 | bmad-loop's repo skills match the installed package | none observed |
| 25.3 | Every spec folder accepts a 6.11 bmad-spec update | none observed |
| 25.4 | The 0.10/0.11 policy knobs are governable | none observed |
| 25.5 | Marshal speaks the 0.11 status vocabulary | none observed |
| 25.6 | A hand-driven run's deferrals reach the ledger unaided | none observed |
| 25.7 | The factory's living docs are re-grounded, with a named owner | none observed |
| 25.8 | The living factory docs are re-grounded and the drift baseline is stamped aft... | none observed |
| 25.9 | The living factory docs follow conda-forge-expert v8.109.0 | none observed |
| 25.10 | The epics file's frontmatter counts match its epics and stories | none observed |
| 26.1 | Extract the loop/runner hook | none observed |
| 27.1 | SKF domain skill and BMAD persona for marshal | none observed |
| 27.2 | First portal slice — list loop homes | `src/shared/packages/pyforge-marshal/tests/meta/test_27_2_portal_loop_homes.py` |
| 28.1 | The context policy block, rendered once for both engines | none observed |
| 28.2 | Wire compression at the harness seam | none observed |
| 28.3 | Genesis seeds the token-economy kit | none observed |
| 28.4 | Savings telemetry in journals and status | none observed |
| 28.5 | The pinned wrapped-vs-unwrapped benchmark | none observed |
| 28.6 | The graduated compression ladder | none observed |
| 28.7 | Index freshness is an advisory finding | none observed |
| 28.8 | Derived context recomputes only on source change | none observed |
| 28.9 | Planning-graph retrieval behind the Scribe seam | none observed |
| 28.10 | The model-cost catalog makes spend legible in dollars | none observed |
| 28.11 | Difficulty tiers route across providers and pools | none observed |
| 28.12 | Dependency-derived dispatch ordering | none observed |
| 28.13 | Sanctioned retry after an operator-initiated stop | none observed |
| 28.14 | Auto-derived effective surface, no manual per-story widening | none observed |
| 28.15 | Scope-violation enforcement mode, policy-declared, default warn | none observed |
| 28.16 | Parallel dispatch fan-out when deps and surfaces are disjoint | none observed |
| 28.17 | Verify-fail terminalization and transient auto-redispatch | none observed |
| 28.18 | Re-preflight when the refuse predicate can change | none observed |
| 28.19 | Missing-spec escalates, never idle-with-backlog | none observed |
| 28.20 | CAP-4 land heals mechanical and DIRTY PRs | none observed |
| 28.21 | Push the dispatch branch before verify can strand it | none observed |
| 28.22 | Verify blast radius is pre-existing-gate, not story-refuse | none observed |
| 28.23 | Stranded-work signal after terminal verify-fail | none observed |
| 28.24 | Supervisor finalizes when the harness cannot run shell | none observed |
| 28.25 | Finalize escalations self-clear past a later success | none observed |
| 28.26 | CAP-4's own feed-sync guards missing keys too, not just regressions | none observed |
| 28.27 | Planning-graph is proven live for dispatch — extend the win fleet-wide | none observed |
| 28.28 | Scribe exposes caller-declared derived-context refresh, closing the CAP-5/CAP... | none observed |
| 28.29 | Wire is dead for cursor specifically — copilot is a real but uncertain altern... | none observed |
| 28.30 | Output (caveman) compresses dispatch sessions too, not just spin | none observed |
| 28.31 | Structure-graph (codegraph) for dispatch — provisioning cost weighed against ... | none observed |
| 28.32 | Derived-context and output roll out fleet-wide | none observed |
| 28.33 | The structure-graph reference is wired for loop, unblocking the already-built... | none observed |
| 29.1 | A done spec HALTs unless follow-up is true | none observed |
| 29.2 | Harness `done` is CAP-4 only — never another session | none observed |
| 30.1 | The retired-ID guard follows the 6.12 shim roster | none observed |
| 30.2 | The project-context surface follows 6.12 (D1) | none observed |
| 30.3 | Documentation pointers follow 6.12 | none observed |
| 30.4 | bmad-loop's repo skills match the installed package — by test | none observed |
| 30.5 | Every live caller follows the shim retirement | none observed |
| 31.1 | TEA's workflows produce every station's test architecture | none observed |
| 31.2 | The generator, its meta-tests and its pixi tasks retire behind the equivalenc... | none observed |
| 31.3 | `tea-test-review` is a marshal review lens | none observed |
| 31.4 | Every in-place-edited installer-owned file is governed by a marshal spec surface | none observed |
| 31.5 | Loop-home readiness is defined for the cutover flip | none observed |
| 31.6 | `bmad-os-gh-triage` and `multi-repo-git-ops` are marshal-wielded | none observed |
| 32.1 | The operating-model standard is 6.12-accurate and derives what it can | none observed |
| 32.2 | Declared Python floor equals the tested floor | none observed |
| 32.3 | Dated planning artifacts are machine-classifiable | none observed |
| 32.4 | No artifact survives that the toolchain no longer produces | none observed |
| 32.5 | One test-suite vocabulary across the fleet | none observed |
| 32.6 | Governance documents cannot go stale silently | none observed |
| 32.7 | Coverage is measured on all eight stations before any floor is enforced | none observed |
| 32.8 | Every caller and CI lane follows the convergence | none observed |
| 32.9 | governance currency does not check a cited path under `.agents/` | none observed |
| 33.1 | Measurement first — the benchmark artifact, with real savings getters | none observed |
| 33.2 | The layers are enabled on `factory dispatch` | none observed |
| 33.3 | The layers are enabled on `factory loop`, or spin is declared a two-layer engine | none observed |
| 33.4 | CAP-18 — one publisher: run state and savings telemetry reach the supervisor | none observed |
| 33.5 | Risk-tiered review depth gets a producer and a caller | none observed |
| 33.6 | Adaptive tiering is fed on all eight stations, and the floor-raise reaches di... | none observed |
| 33.7 | The two Epic-20 watchdogs observe the plane the estate actually runs | none observed |
| 33.8 | The first live fan-out wave, on a real `dispatch.max_parallel` key | none observed |
| 33.9 | `verify_scope` guards `marshal factory dispatch` | none observed |
| 33.10 | The CFE pin is derived, never stamped | none observed |
| 33.11 | Attribution becomes unforgeable before the Track serves a second principal | none observed |
| 33.12 | CAP-1/2/4/5 in effect — held runs, publisher identity, and the loop-home read... | none observed |
| 33.13 | CAP-3's mechanism tier — the automated proof `platform-ci-local` gates on | none observed |
| 33.14 | CAP-5's deployed profile — a real device-code/PKCE `pyforge login` | none observed |
| 33.15 | The tier map names Cursor models before any unattended drain | none observed |
| 33.16 | A tier stage bmad-loop cannot launch keeps the baseline | none observed |
| 34.1 | `factory loop` refuses a second launch against a live loop home | none observed |
| 34.2 | A dispatch/loop session's worktree is checkpointed before it can be lost to a... | none observed |
| 34.3 | `factory drain` tells a crashed session apart from a genuinely failed one | none observed |
| 34.4 | The ATTENTION-block's own refused-verdict check gets the same test coverage i... | none observed |
| 35.1 | A templated-form merge subject is corroborated against the querying project's... | none observed |
| 36.1 | Root pixi.toml and the catalog document every station's already-shipped, undo... | none observed |
| 36.2 | `llms-full-check` reads every station's own nested manifest, not just root pi... | none observed |
| 37.1 | Phase 0 — mechanical debt to zero before any semantic audit | none observed |
| 37.2 | Phase 1 — every remaining story gets a cited verdict | none observed |
| 37.3 | Phase 2 — the five completed stations audited at equal rigor | none observed |
| 37.4 | Phase 2b — all 61 Dreams dispositioned | none observed |
| 37.5 | Phase 3 — decomposition only behind a landed gate report | none observed |
| 37.6 | Phase 4 — the operator resumes on measured artifacts | none observed |
| 38.1 | Every station's epics doc is swept for forward-epic dependencies | none observed |
| 38.2 | A forward-dependent story is structurally non-actionable | none observed |
| 38.3 | A permanent detector prevents recurrence | none observed |
| 38.4 | An unparseable epics format is reported honestly, never silently clean | none observed |
| 39.1 | A null harness run id recovers by filesystem discovery | none observed |
| 39.2 | A genuinely unrecoverable run still degrades honestly | none observed |
| 40.1 | One canonical epics.md, with landed story identity preserved | none observed |
| 40.2 | One contiguous FR space, and every installer-only namespace decided | none observed |
| 40.3 | Both CLI contradictions are decided, not flagged | none observed |
| 40.4 | No document still frames it as a separate thing | none observed |
| 40.5 | One dashboard row, and no code reference to the retired name | none observed |
| 41.1 | Dead scaffolding is archived, never deleted | none observed |
| 41.2 | Templated fiction is replaced with real content | none observed |
| 41.3 | Stale pointers and off-convention layouts are corrected | none observed |
| 41.4 | The currency detector is fixed before its data is caught up | none observed |
| 42.1 | A co-governed file is clean when any one of its governing specs reconciled it | none observed |
| 42.2 | Overlap tolerance narrows a false positive without widening what counts as re... | none observed |
| 43.1 | The citation detector shows everything it knows | none observed |
| 44.1 | `marshal watch` ports the operator's ritual into a real CLI verb | none observed |
| 44.2 | `marshal watch` is reachable over MCP | none observed |
| 44.3 | The Marshal persona can offer "watch a run" as a menu action | none observed |
| 44.4 | `marshal watch`'s report is viewable in the portal | none observed |
| 45.1 | A pixi task generates `.mdc` from `SKILL.md` | none observed |
| 45.2 | A drift detector fails a stale generated `.mdc` | none observed |
| 45.3 | The pilot pair uses Task when available and HALTs when it is not | none observed |
| 46.1 | A bare clone bootstraps the substrate | none observed |
| 46.2 | The canonical context bundle is digest-pinned | none observed |
| 46.3 | `scribe capture` is the blessed session-close ritual | none observed |
| 46.4 | Wire auto resolves against the declared wrapper | none observed |
| 46.5 | The journal splits silent saves from configured layers, and the rollup speaks... | none observed |
| 46.6 | An interactive session whose layers lapse gets a persistence advisory | none observed |
| 46.7 | The docs name marshal dispatch and spin the execution front door | none observed |
| 46.8 | The interactive Claude session path is one documented invocation | none observed |
| 46.9 | Benchmark legs run per layer with cache-hit rates | none observed |
| 46.10 | The matrix tells the truth, copilot wrapper, gemini probe, per-currency cells | none observed |
| 46.11 | The dispatched Claude session is launched with the instruction-file mode pinned | none observed |
| 46.12 | Marshal's shell-outs name the Guild env | none observed |
| 47.1 | A bmad-loop dev pass automatically receives relevant scribe feedback before i... | none observed |
| 47.2 | A bmad-loop review pass sees the same scoped feedback the dev pass saw | none observed |
| 47.3 | The recall-injection layer composes with the existing [context] pipeline | none observed |
| 47.4 | A genuine recall miss injects nothing, never a fabricated confidence claim | none observed |
| 50.1 | A landing never re-dispatches the story it just landed | none observed |
| 50.2 | A harness's own usage-wall wording is a transient outcome | none observed |
| 50.3 | `--harness` outranks a dead tier-map harness | none observed |
| 50.4 | Landing evidence carries the station in every shape | none observed |
| 50.5 | The promoter reads a spec through its banner | none observed |
| 51.1 | Verification sees the merge result | none observed |
| 51.2 | The landing record follows the session's write, not the primary's directory | none observed |
| 51.3 | The campaign reads the ledger it just promoted | none observed |
| 51.4 | A blocked outcome never lands | none observed |
| 51.5 | MRS-DISP-043 speaks for an uncatalogued model | none observed |
| 51.6 | `marshal watch` follows the engine that is actually driving the station | none observed |
| 51.7 | Landing evidence is intent-scoped, not just station-scoped | none observed |
| 51.8 | The banner-skip family is complete | none observed |
| 51.9 | The campaign reads the ledger it just promoted (re-mint of 51.3) | none observed |
| 51.10 | The watch's marshal-status probe is executable and proven against the real in... | none observed |
| 51.11 | A session that halts blocked with its verdict uncommitted is a blocked outcom... | none observed |
| 51.12 | A dispatch-only checkout still has fleet rows | none observed |
| 51.13 | The watch reads the dispatch verdict in the supervisor's own vocabulary | none observed |
| 52.1 | The six accumulated violations are cleared | none observed |
| 52.2 | The conformance suite is a PR gate | none observed |
| 53.1 | The dispatched session is told and gated like a loop session | none observed |
| 53.2 | The landing reconciles from git facts and runs intake | none observed |
| 53.3 | The supervisor entrypoint reaches the floor | none observed |
| 53.4 | A dispatch landing leaves every Spec it touched stampable | none observed |
| 54.1 | The hand ledger sync repairs unrelated feed drift instead of refusing | none observed |
| 55.1 | The 7 non-marshal stations stop overriding `[context]` and inherit the clean ... | none observed |
| 56.1 | A refused landing whose story has since landed reads as superseded | none observed |
| 57.1 | A refresh pushes its own fast-forward to `main` with the journaled preflight ... | none observed |
| 58.1 | `merge_tree_conflict_paths` reads git's own conflicted-file list | none observed |
| 59.1 | A ledger-only conflict is healed by a merge of `origin/main`, not a union commit | none observed |
| 60.1 | Every remote-tracking read names the full ref | none observed |
| 61.1 | Every local-branch read names the full ref | none observed |
| 62.1 | The kit's branch guards default to the remote-tracking ref | none observed |
| 63.1 | The station-tests lane picks suites from the remote-tracking ref | none observed |
| 64.1 | The dispatch worktree carries its own scope, never the shared marker | none observed |
| 65.1 | A drain plan reports every refusal it can decide before launch | none observed |
| 65.2 | A story whose spec cannot bind is refused before a session is spent | none observed |
| 66.1 | Finalize carries a recommended follow-up review into the deferred-work ledger | none observed |
| 66.2 | Every landed follow-up recommendation is backfilled and held by a meta test | none observed |
| 67.1 | A landed dispatch reads completed when the primary checkout cannot be fast-fo... | none observed |
| 68.1 | A landing's ledger promotion reaches origin/main, and a failed one is never s... | none observed |
| 69.1 | The switch script runs where it is documented to run | none observed |
| 70.1 | Seed check judges the paths the manifest means, never its placeholders | none observed |
| 70.2 | Seed check honours recorded skips, and every verb records directory entries | none observed |
| 71.1 | The front door names the environment a roster station runs in | none observed |
| 71.2 | The front door runs a roster station that is not installed here in its own en... | none observed |
| 71.3 | The front door treats every station as installed in an environment that insta... | none observed |
| 72.1 | The dispatch supervisor reads merge facts from origin/main | none observed |
| 73.1 | A follow-up review run is judged and landed by its own branch | none observed |
| 73.2 | A drain schedules the follow-up review a landed story recommended | none observed |
| 74.1 | The testing kit runs a story in both flag states through one fixture | none observed |
| 74.2 | Dispatch refuses a story the flag gate would red, before any session starts | none observed |
| 74.3 | bmad-spec, bmad-build and bmad-tea carry the flag mandate in their overrides | none observed |
| 75.1 | fleet_scan reads archived Dreams from the archive | none observed |
| 76.1 | bmad_drift_check.py's --specs mode retires | none observed |
| 77.1 | Dispatch seeds each worktree's codegraph index from the shared base and syncs it | none observed |
| 78.1 | A landing unions append-only memlogs instead of refusing | none observed |
| 79.1 | A landing promotes the story's Tier-3 feed row and its tracked spec, not only... | none observed |
| 79.2 | Dispatch verification runs `lint-types`, and the "stopgap" surfaces stop call... | none observed |
| 80.1 | A dispatch landing waits for its PR's checks and refuses on a red one | none observed |
| 81.1 | A drain cycle whose wave holds every story reports held instead of crashing | none observed |
| 81.2 | The drain plan reads a prose park only where one is written, never in a story... | none observed |
| 81.3 | The campaign supervisor keeps --retry-environment-blocks across its cycles | none observed |
| 82.1 | Gate evaluate finds the real repository under an installed package and never ... | none observed |
| 82.2 | Marshal land keeps a live run's branch and home while its engine is alive, ev... | none observed |
| 82.3 | A landing claims only committed promotions, rejects a malformed merge templat... | none observed |
| 82.4 | The supervisor attaches despite a quarantined launch, journals its spawn and ... | none observed |
| 82.5 | Budget and idle signals judge staleness monotonically, keep a story's breach ... | none observed |
| 82.6 | A resumed run escalates against the ceilings it launched under and journals b... | none observed |
| 82.7 | Factory spin refuses a second live run and reports a child that dies before i... | none observed |
| 82.8 | Status reads landings the way deploy does and filters findings with rows, and... | none observed |
| 82.9 | VCS commit text is declared egress and gate evaluate writes a redacted gate r... | none observed |
| 82.10 | A parallel wave journals each member's own outcome and refuse predicate | none observed |
| 82.11 | Seed apply refuses an escaping manifest path per entry and guards never-write... | none observed |
| 82.12 | Seed apply binds a plan to its repository, refuses a directory target with a ... | none observed |
| 82.13 | A marker opt-out is representable for every artifact, accepted by preconditio... | none observed |
| 83.1 | Dispatch liveness proves a pid is the session it launched | none observed |
| 83.2 | Every station's dispatch verification runs the checks that read the whole tree | none observed |
| 83.3 | The landing heal unions appended deferred-work rows the way it unions memlog ... | none observed |
| 83.4 | A serial campaign holds the next overlapping story while a refused story is u... | none observed |
| 83.5 | A campaign supervisor keeps ticking through fleet-lock contention | none observed |
| 83.6 | Dispatch resyncs a stale codegraph index before it launches a session | none observed |
| 83.7 | A re-dispatch after a refused landing lands the existing branch without a new... | none observed |
| 83.8 | Dispatch hands a session a story status bmad-build-auto recognizes | none observed |
| 83.9 | Dispatch applies ruff format to a story's files before it verifies | none observed |
| 83.10 | A verification refusal never relaunches a fresh session or raises the model | `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_retry_83_10.py` |
| 83.11 | The landing heal unions appended team-memory index lines | none observed |
| 83.12 | Dispatch verification runs the coverage gate of every station the story touches | none observed |
| 83.13 | The landing heal keeps the team-memory index's blank lines | none observed |
| 83.14 | A manual merge mid-dispatch never strands the session's fixes | none observed |
| 83.15 | Dispatch applies ruff's safe fixes before it verifies | none observed |
| 83.16 | Dispatch finalize commits paths with spaces | none observed |
| 83.17 | Dispatch refuses a commit that carries an attribution trailer | none observed |
| 83.18 | A re-dispatched send-back waits for its landing review | none observed |
| 83.19 | Dispatch never commits the CFE surface outside a sanctioned retro | none observed |
| 83.20 | Landing finalize never promotes a Tier-3 spec the ledger does not list | none observed |
| 83.21 | Landing finalize writes the epic roll-ups the sync writes | none observed |
| 83.22 | The landing's ledger guard judges the twin it overwrites | none observed |
| 83.23 | Dispatch verification runs the cross-station meta-tests that read the story's... | none observed |
| 83.24 | A rename out of the CFE surface is caught, and the station guards read the on... | none observed |
| 83.25 | A Cursor dispatch session never attributes its commits to the agent | none observed |
| 84.1 | An operator-run refresh reads every harness's live model list and reports drift | none observed |
| 84.2 | The model-list refresh tests can fail, and a partial listing is never complete | none observed |
| 85.1 | A verification refusal goes back to the session that wrote the change for one... | none observed |
| 85.2 | A fix turn that turns verification green lands, and survives a supervisor res... | none observed |
| 85.3 | The fix turn is safe to switch on in dev and staging | none observed |
| 85.4 | The fix turn's redaction never hangs the supervisor or hides what the fix needs | none observed |
| 85.5 | The verify fix turn's edits get the spec-surface reconcile before re-verifica... | none observed |
| 85.6 | A fix turn re-runs only the failing commands and knows the flag checklist | none observed |
| 85.7 | A cross-surface refusal gets the same one fix turn | none observed |
| 86.1 | Seed honours recorded skips, refuses shared manifest paths, and pins director... | none observed |
| 86.2 | local-recipes is genesis-adopted so the seed-adopt oracle goes green | none observed |
| 86.3 | Spin and the journal clean up a failed launch and record what they ran | none observed |
| 86.4 | Status, the drain plan and the ledger publish read the station as it is | none observed |
| 86.5 | The chain tooling sheds its retired and noisy paths | none observed |
| 86.6 | The test-coverage matrices are regenerated and their check blocks drift | none observed |
| 86.7 | The session-close docs name the context advisory and the retired-id guard sca... | none observed |
| 86.8 | Path-form spec cites count as missing, and the retired chain verb leaves no t... | none observed |
| 87.1 | The sweeper reaches remote branches and never deletes a protected ref | none observed |
| 87.2 | The unpushed-work detector fails closed and never prints a tag-minting remedy | none observed |
| 87.3 | Preserved work has one grammar and one verb | none observed |
| 87.4 | Spin parks every attempt as a preserve tag before bmad-loop can prune it | none observed |
| 87.5 | Dispatch and drain preserve a stopped story's work as a tag on origin | none observed |
| 87.6 | Land, retire and the station branch never fight the protected list | none observed |
| 87.7 | Teardown refuses to remove a loop home that holds unpreserved work | none observed |
| 87.8 | The sweeper preserves to tags and retires promoted engine scratch | none observed |
| 87.9 | Every preserve reader sees preserve tags and origin | none observed |
| 87.10 | Merged-check objects never enter the object store | none observed |
| 87.11 | The build skills and recovery recipes preserve before they revert or rebuild | none observed |
| 87.12 | Legacy refs are promoted and attempt-preserve leaves the protected list | none observed |
| 87.13 | Nothing in a loop home prunes a preserve or rewrites a station branch | none observed |
| 87.14 | The sweeper reports stale-locked agent worktrees and orphan directories | none observed |
| 87.15 | A preserve reaches origin only through the content gate | none observed |
| 87.16 | The orphaned tips are re-preserved as local archive tags | none observed |
| 87.17 | The legacy promoter reads every commit's bytes | none observed |
| 87.18 | The legacy promoter lists every legacy ref | none observed |
| 87.19 | The content gate judges only what a push sends | none observed |
| 87.20 | The sweeper keeps a branch whose archive twin is refused, and never retires main | none observed |
| 87.21 | The sweeper names a way out of each refusal, and the tag that holds a deleted... | none observed |
| 87.22 | Every sweep refusal names its next step, and the local path says why it kept ... | none observed |
| 87.23 | The sweep's delete is tested against a real origin | none observed |
| 87.24 | The delete-refusing test hook ignores the machine's own git config | none observed |
| 87.25 | a preserve snapshot commit has a fixed date | none observed |
| 88.1 | Marshal commits a tracked file under an ignored directory | none observed |
| 89.1 | A re-dispatch never lands a story whose review failed | `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_land_only_spec_gate_89_1.py` |
| 90.1 | The dispatch supervisor records completion only after the harness session has... | none observed |
| 91.1 | A corrupt `environment.yaml` never lands | none observed |
| 92.1 | The dispatch supervisor reads session liveness correctly and never treats a v... | none observed |
| 93.1 | Every live session gets the recall its layer promises, and the run records th... | none observed |
| 94.1 | The review gate orders review entries by their real commit times | none observed |
| 94.2 | A held PR is marked ready when its landing review passes | none observed |
| 95.1 | Dispatch applies ruff to a story's files under each tree's own config | none observed |
| 96.1 | A story spec carries each frontmatter key once | none observed |
| 97.1 | Seed accept records an intended edit, and repo-owned files leave the guard | none observed |
| 97.2 | A seed update dry run on an adopted repo plans only real changes | none observed |
| 98.1 | Two marshal tests stop failing every local preflight | none observed |
| 99.1 | Seed check probes its tools at once and says when a probe timed out | none observed |
| 100.1 | A landing records which CI surfaces were paused when it merged | none observed |
| 101.1 | The landing line lists every surface the CI master switch pauses | none observed |
| 102.1 | A landing reuses its verified verdict when only a merge of main moved the branch | none observed |
| 103.1 | The marshal-mcp server starts on the official SDK, and preflight proves it | none observed |
| 104.1 | The .mcp.json marshal renders never makes a loop home dirty | none observed |
| 105.1 | Every marshal PRD FR arrow names the Spec capability that realizes it | none observed |
| 106.1 | Every marshal seed-installer FR names the capability that realizes it | none observed |
| 106.2 | FR-144..FR-147 trace to the capabilities the fold dropped | none observed |
| 107.1 | A refresh or a sync never carries a stale-slug story key | none observed |
| 108.1 | Every marshal requirement cites a capability, the Spec's cut text is restored... | none observed |
| 108.2 | 108.2: Every marshal NFR names the capabilities it bounds | none observed |
| 109.1 | Marshal's five loose spec files move to the archive home | none observed |
| 110.1 | the front door names the environment a roster station runs in sits behind a k... | none observed |
| 110.2 | loop homes and isolation sits behind a kill switch | none observed |
| 110.3 | supervised unattended runs sits behind a kill switch | none observed |
| 110.4 | gates you can run sits behind a kill switch | none observed |
| 110.5 | fleet visibility sits behind a kill switch | none observed |
| 110.6 | policy composition sits behind a kill switch | none observed |
| 110.7 | operating model as data sits behind a kill switch | none observed |
| 110.8 | managed-region upgrades sits behind a kill switch | none observed |
| 110.9 | adopt onto a living repo sits behind a kill switch | none observed |
| 110.10 | seed check in CI sits behind a kill switch | none observed |
| 110.11 | adapters from one contract sits behind a kill switch | none observed |
| 110.12 | genesis-owned state file sits behind a kill switch | none observed |
| 110.13 | Supervisor finalizes when the harness cannot run shell sits behind a kill switch | none observed |
| 110.14 | `marshal watch` reports what changed and a recommended delay sits behind a ki... | none observed |
| 110.15 | completion is judged from git and process facts, never self-reports sits behi... | none observed |
| 110.16 | a session's self-report is input to verification, never the verdict sits behi... | none observed |
| 110.17 | dispatch lands through existing landing machinery, never a second path sits b... | none observed |
| 110.18 | one story in flight per station, cross-station dispatches run concurrently si... | none observed |
| 110.19 | `branch_merged` is never true on ancestry alone sits behind a kill switch | none observed |
| 110.20 | after harness exit, at most one follow-up review, then land sits behind a kil... | none observed |
| 110.21 | declared context pipeline sits behind a kill switch | none observed |
| 110.22 | promotion runs on landing, not on memory sits behind a kill switch | none observed |
| 110.23 | a dispatch-only checkout still has fleet rows sits behind a kill switch | none observed |
| 110.24 | marshal's shell-outs name the Guild env sits behind a kill switch | none observed |
| 110.25 | a loop-home refresh sends its proven fast-forward past the pre-push preflight... | none observed |
| 110.26 | a follow-up review a landed story recommends is carried into the deferred-wor... | none observed |
| 110.27 | a landing's ledger promotion reaches origin/main, and a failed one is never s... | none observed |
| 110.28 | the switch script runs where it is documented to run, or says in one line why... | none observed |
| 110.29 | `marshal seed check` judges the paths the manifest means, never its unrendere... | none observed |
| 110.30 | a drain runs the follow-up review a landed story recommended, gated by its de... | none observed |
| 110.31 | every dispatch session opens on the shared codegraph index sits behind a kill... | none observed |
| 110.32 | a landing unions append-only memlogs instead of refusing sits behind a kill s... | none observed |
| 110.33 | an operator-run refresh reads every harness's live model list and reports dri... | none observed |
| 110.34 | a dev pass receives relevant team-memory feedback before it starts sits behin... | none observed |
| 110.35 | a review pass sees the same feedback the dev pass saw sits behind a kill switch | none observed |
| 110.36 | the recall injection is its own [context] layer sits behind a kill switch | none observed |
| 110.37 | a recall miss or failure injects nothing sits behind a kill switch | none observed |
| 110.38 | 110.38: the retrofit kill switches retire on their cleanup date | none observed |
| 111.1 | Marshal's 54 archived Dreams leave the live tree | none observed |
| 112.1 | Marshal's absorbed Spec folders move to the archive home | none observed |
| 113.1 | marshal factory challenge runs a fresh-context review of one chain artifact | none observed |
| 113.2 | the challenge policy block configures the challenger and absent means off | none observed |
| 113.3 | dispatch runs the readiness stage before the dev session starts | none observed |
| 113.4 | the drift stage reads an epic's code against its Spec at retro time | none observed |
| 113.5 | one audit sweep reports where the fleet stands | none observed |
| 113.6 | an accepted finding travels the chain's only write path | none observed |
| 113.7 | the first fleet audit runs and lands its residue | none observed |
| 113.8 | a challenge that did not fully run never reads as clean, and watch shows the ... | none observed |
| 113.9 | the challenger model is a Claude entry of marshal's own catalog | none observed |
| 113.10 | the challenge session carries no house context, checked at runtime | none observed |
| 113.11 | the challenger checks its preconditions before it spawns a reviewer | none observed |
| 113.12 | each stage names its standard, and decompose reads its Spec's capability range | none observed |
| 113.13 | resolve writes only marshal's Spec and prints the memlog command for any other | none observed |
| 113.14 | a challenge run has a ceiling, and --audit a section selector | none observed |
| 113.15 | the challenge session can write its report | none observed |
| 113.16 | a Sonnet can challenge every station | none observed |
| 113.17 | drift refuses a model a spin session can run on | none observed |
| 113.18 | The first automated audit lands its residue | none observed |
| 113.19 | An audit run reads the Dream entry its slice cites | none observed |
| 113.20 | do the EGM plugin's 0.2.0 adapters keep what marshal assumes | none observed |
| 114.1 | Every marshal capability carries a marker that matches the ledger, and the Sp... | none observed |
| 114.2 | No marshal capability or Constraint names a file, flag, verb or skill that is... | `src/shared/packages/pyforge-marshal/tests/meta/test_spec_names_live_paths.py` |
| 114.3 | Marshal's public contract is one companion, and a meta-test keeps it complete | `src/shared/packages/pyforge-marshal/tests/meta/test_public_contract.py` |
| 115.1 | Marshal finds the checkout and the loop home through its guarded roots, and t... | `src/shared/packages/pyforge-marshal/tests/meta/test_no_loop_home_run_state_read.py`, `src/shared/packages/pyforge-marshal/tests/meta/test_no_loop_home_run_state_read_doctor_live_tree.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_checkout_root.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_watch.py` |
| 115.2 | A landing reaches the spec-surface verdict through Doctor's command, never an... | `src/shared/packages/pyforge-marshal/tests/meta/test_no_doctor_internals_import.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_landing.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_supervisor_verify_fix.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_doctor_cli_adapter.py` |
| 115.3 | marshal-mcp registers every tool it lists, and a seed failure exits with the ... | `src/shared/packages/pyforge-marshal/tests/meta/test_ad7_verdict_sole_ownership.py`, `src/shared/packages/pyforge-marshal/tests/meta/test_mcp_server_registers_every_tool_spec.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_mcp_story_103.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_mcp_tools.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_seed_exit_codes_at_main.py` |
| 115.4 | Marshal's forge repository is the root of record's | `src/shared/packages/pyforge-marshal/tests/meta/test_no_hardcoded_forge_repo.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_forge_root.py` |
| 116.1 | A marshal test fails, never skips, when the tree it reads is absent | `src/shared/packages/pyforge-marshal/tests/integration/test_local_recipes_empty_plan.py`, `src/shared/packages/pyforge-marshal/tests/meta/test_derived_context_skill_contract.py`, `src/shared/packages/pyforge-marshal/tests/meta/test_planning_graph_skill_contract.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_bmad_loop_status_vocabulary.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_live_tree.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_verification.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_verification_live_tree.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_harness_policy_render.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_model_cost.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_model_cost_live_tree.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_policy.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_policy_live_tree.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_upstream_cli.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_upstream_cli_live_tree.py` |
| 116.2 | Marshal's suite runs as a package-local half and a live-tree half | none observed |
| 116.3 | The four largest landing and challenge test modules keep their package-local ... | none observed |
| 116.4 | A package-half test that opens a repository file outside the package fails, w... | `src/shared/packages/pyforge-marshal/tests/meta/test_tree_read_guard.py` |
| 116.5 | The change closes on a reconciled marshal Spec: shipped markers, one surface ... | none observed |
| 117.1 | Every core test module that reads the repository carries the live_tree marker | none observed |
| 117.2 | One function answers the root of record and the forge slug | none observed |
| 117.3 | A missing purge list keeps a preserve tag local instead of crashing the push | none observed |
| 117.4 | The leaf's public surface is written down, and the suite reds what it lacks | none observed |
| 117.5 | The core Spec says what the leaf is, and carries Epic 117's capabilities | none observed |
| 117.6 | A station left out of a kernel guard is left out path by path, and the list o... | none observed |
| 117.7 | The flag reader's tests run from the package alone | none observed |
| 117.8 | The kernel Specs are reconciled and stamped once, after the last edit on the ... | none observed |
| 118.1 | The testing kit's suite runs without the host, and its public surface is writ... | none observed |
| 118.2 | The testing charter says what was built, and carries Epic 118's capabilities | none observed |
| 119.1 | A challenge run past its ceiling is checked without a race | `src/shared/packages/pyforge-marshal/tests/unit/test_factory_challenge.py` |
| 120.1 | The dispatch-verification fakes match a command by its words | `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_environment_yaml.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_verification_live_tree.py` |
| 121.1 | Teardown compares tips, a bad environment is a usage error, and a required ch... | `src/shared/packages/pyforge-marshal/tests/unit/test_cli.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_forge_gh.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_init_teardown_preserve.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_teardown_preserve.py` |
| 122.1 | Marshal's verdict and seed take their exit codes from the declaration | `src/shared/packages/pyforge-marshal/tests/meta/test_verdict_reads_the_exit_declaration.py` |
| 123.1 | The citation detector holds station source to the tag rule | none observed |
| 124.1 | Marshal's verbs take both spellings for JSON | none observed |
| 125.1 | Marshal's loop-runner plugin is registered under marshal's name | `src/shared/packages/pyforge-marshal/tests/unit/test_loop_runner_hook.py` |
| 126.1 | Three open rows close: classify is total, the live-path guard holds no dead e... | `src/shared/packages/pyforge-marshal/tests/meta/test_spec_names_live_paths.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_verdict.py` |
| 127.1 | The TEA generator links a story to a test file by whole name parts | `src/shared/packages/pyforge-marshal/tests/meta/test_tea_architecture_generator.py` |
| 128.1 | The landing heal unions appended team-memory hub lines | `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_land_heal.py` |
| 129.1 | A sample of the 2026-11-05 audit's untriaged findings is triaged and recorded | none observed |
| 129.2 | The 27 reviewed legacy twins are marked in the promote manifest | none observed |
| 130.1 | The challenge prompt maps a persona's Blocker, Major and Nit to a severity | `src/shared/packages/pyforge-marshal/tests/unit/test_challenge_core.py` |
| 130.2 | Marshal's skill and glossary say what the challenge and the harness flag do | none observed |
| 130.3 | The dates rule and the fold rule say what the repository holds | none observed |
| 131.1 | Marshal's skill citations are checked at their lines | none observed |
| 132.1 | The deck scan follows the retired decks and the Design head's retirement | none observed |
| 133.1 | The policy rule names the four layers the code folds | none observed |
| 134.1 | the ledger closes the rows the burn-down found done | none observed |
| 134.2 | the burn-down's quick fixes | none observed |
| 135.1 | an unattended dispatch runs only on a harness whose deny hook is live-verified | none observed |
| 136.1 | the loop-home root resolves in one leaf function | none observed |
| 136.2 | an Antigravity dispatch profile launches agy once its hook is live-verified | `src/shared/packages/pyforge-marshal/tests/meta/test_ad11_write_boundary.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_harness_profile.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_harness_profile_antigravity.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_hook_listing.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_workspace_trust.py` |
| 136.3 | a Codex dispatch profile launches codex once its hook is live-verified | `src/shared/packages/pyforge-marshal/tests/unit/test_harness_profile.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_workspace_trust.py` |
| 136.4 | marshal completes the tracked skill links in a loop home | `src/shared/packages/pyforge-marshal/tests/integration/test_init_worktree.py` |
| 136.5 | marshal merges its MCP entry into the tracked .mcp.json in a loop home | `src/shared/packages/pyforge-marshal/tests/integration/test_init_worktree.py`, `src/shared/packages/pyforge-marshal/tests/meta/test_ad11_write_boundary.py` |
| 136.6 | the Devin dispatch profile launches the installed Devin CLI | `src/shared/packages/pyforge-marshal/tests/unit/test_harness_profile.py` |
| 136.7 | the advisory lock holds against every contender | `src/shared/packages/pyforge-marshal/tests/unit/test_deploy.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_fs_local.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_promote_sprint_status_regressions.py` |
| 136.8 | marshal init provisions the top-level implementation-artifacts link | `src/shared/packages/pyforge-marshal/tests/unit/test_init.py` |
| 136.9 | marshal preflight checks a loop home without writing | none observed |
| 137.1 | dispatch reads the Cursor hook record through the repo overlay | `src/shared/packages/pyforge-marshal/tests/meta/test_harness_profiles_live_verified.py` |
| 138.1 | marshal reads a Deps field through one grammar | `src/shared/packages/pyforge-marshal/tests/meta/test_deps_parsers_agree_on_the_fleets_epics.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_deps_parsers_agree.py` |
| 139.1 | one resolver and one reader for the planning store, in pyforge-core | none observed |
| 139.2 | factory dispatch and drain run one ticket on the v7 build contract | none observed |
| 139.3 | the testing kit builds a ticket tree a test can read | none observed |
| 139.4 | the story feed and the story key come from the ticket tree | none observed |
| 139.5 | a dependency on another station's story holds a ticket back | none observed |
| 139.6 | a landing marks the plan done and reads no feed or ledger | none observed |
| 139.7 | factory loop refuses by name and the loop homes are parked | none observed |
| 139.8 | the station policy lives in the initiative folder | `src/shared/packages/pyforge-marshal/tests/unit/test_harness_policy_render.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_policy.py` |
| 139.9 | marshal's build-session rules are overrides and gates | `src/shared/packages/pyforge-marshal/tests/meta/test_derived_context_skill_contract.py`, `src/shared/packages/pyforge-marshal/tests/meta/test_planning_graph_skill_contract.py` |
| 139.10 | a dispatch worktree is its own project root | none observed |
| 139.11 | one table maps every ticket status, built among them | `src/shared/packages/pyforge-marshal/tests/unit/test_bmad_loop_status_vocabulary.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_findings.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_promotion.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_ticket_status.py` |
| 139.12 | the challenge stages read the ticket tree | `src/shared/packages/pyforge-marshal/tests/unit/test_challenge_core.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_challenge_harness.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_factory_challenge.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_factory_challenge_live_tree.py` |
| 139.13 | the context layer reads the ticket tree | `src/shared/packages/pyforge-marshal/tests/unit/test_cli_benchmark.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_cli_context.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_cli_context_retrieve.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_context_bundle.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_derived_context.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_structure_graph_benchmark_live_tree.py` |
| 139.14 | the fleet scan reads the ticket tree and dates the chain's stages from it | none observed |
| 139.15 | the drift check and the sync runbook follow the store | none observed |
| 139.16 | the test matrix reads the initiative and runs from scripts | `src/shared/packages/pyforge-marshal/tests/meta/test_tea_architecture_drift.py`, `src/shared/packages/pyforge-marshal/tests/meta/test_tea_architecture_generator.py` |
| 139.17 | the seed model follows the v7 store, and the marker, the two links and script... | `src/shared/packages/pyforge-marshal/tests/unit/test_seed_derive_projects_index.py` |
| 139.18 | fleet-picture, watch and status read the ticket tree | `src/shared/packages/pyforge-marshal/tests/unit/test_status.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_watch.py` |
| 139.19 | the citation check and the governance check resolve ids and names after the fold | none observed |
| 139.20 | marshal's skill and persona read v7 | `src/shared/packages/pyforge-marshal/tests/meta/test_skf_domain_skill.py`, `src/shared/packages/pyforge-marshal/tests/meta/test_skill_follows_the_v7_store.py`, `src/shared/packages/pyforge-marshal/tests/meta/test_station_persona.py` |
| 139.21 | marshal's skill projection takes .agents/skills as the real tree | `src/shared/packages/pyforge-marshal/tests/integration/test_init_worktree.py` |
| 139.22 | marshal planning chain-regenerate retires with its modules and their tests | `src/shared/packages/pyforge-marshal/tests/meta/test_ad34_egress_registry_completeness.py`, `src/shared/packages/pyforge-marshal/tests/meta/test_landing_path_names_no_feed_or_ledger.py`, `src/shared/packages/pyforge-marshal/tests/meta/test_ticket_status_literals_stay_in_the_table.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_cursor_launch_config.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_land_heal.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_egress.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_planning_verb_is_gone.py` |
| 139.23 | the kit's ticket-tree builder writes what a reader's fixture needs | none observed |
| 139.24 | marshal adapters smoke stops writing a sprint feed and the feed-only sync and... | none observed |
| 139.25 | deploy's spec promotion, recover-spec, refresh-feed and reconcile's promotion... | `src/shared/packages/pyforge-marshal/tests/meta/test_ticket_status_literals_stay_in_the_table.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_cli.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_deferral_batch_2026_11_29.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_deploy.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_deploy_renderers.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_findings.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_land.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_policy.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_promotion.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_status.py` |
| 139.26 | the drain drops its v6 sprint-ledger fallback and the orphan stage_index_path... | `src/shared/packages/pyforge-marshal/tests/meta/test_landing_path_names_no_feed_or_ledger.py`, `src/shared/packages/pyforge-marshal/tests/meta/test_ticket_status_literals_stay_in_the_table.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_deps_parsers_agree.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_fleet.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_drain_plan.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_vcs_git.py` |
| 139.27 | TicketRow carries notes, after and the description so three readers stop pars... | `src/shared/packages/pyforge-marshal/tests/unit/test_drain_plan.py` |
| 139.28 | the overlap guard and the cross-station advisory read an in-flight ticket's p... | `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_re_preflight.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_station_guard.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_drain_plan.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_drain_reads_the_ticket_tree.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_ticket_dispatch_readers.py` |
| 139.29 | marshal gate evaluate --story reads the ticket's plan | `src/shared/packages/pyforge-marshal/tests/unit/test_cli.py` |
| 139.30 | A Story is minted from a short spec by one command that adds the entry and ap... | `src/shared/packages/pyforge-marshal/tests/unit/test_mint_story.py` |
| 139.31 | two commands leave the v6 folder and write in the station's initiative | none observed |
| 140.1 | the requirement lines of marshal's initiative pass spec_lint | `src/shared/packages/pyforge-marshal/tests/meta/test_spec_names_live_paths.py` |
| 140.2 | the plans and entries of marshal's initiative pass the ticket trace | none observed |
| 140.3 | marshal's open deferral rows from the move's Epic are triaged | `src/shared/packages/pyforge-marshal/tests/integration/test_init_worktree.py`, `src/shared/packages/pyforge-marshal/tests/meta/test_fleet_picture_attention_dispatch_refused.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_harness_done.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_project_root.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_harness_bmadloop_preflight.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_model_list_refresh.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_seed_detect_referenced_deps.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_seed_verbs_update.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_spec_deps.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_status.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_ticket_dispatch_readers.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_ticket_feed.py` |
| 141.1 | a dispatch launches bmad-agent-dev in auto mode | none observed |
| 141.2 | the cursor mdc pilot retires with its build skills | none observed |
| 141.3 | marshal reads no file of the retired build skills | none observed |
| 142.1 | a blocked build and a failed review are read from the v7.3.0 result file | none observed |
| 142.2 | a result file with no `risk` is reviewed in full, and its deferrals reach the... | none observed |
| 142.3 | the compiled skill and the seed template say what the code does | none observed |
| 142.4 | marshal's verification binds to the proof table a v7.3.0 build writes | none observed |
| 142.5 | the land gate reads a result file's sections through a markdown parser | none observed |
| 142.6 | a plan a v7.3.0 build wrote into is read as its result file is | none observed |
| 142.7 | the landing that ends a run reads the build's review | none observed |
| 142.8 | a status file that does not join is refused before landing | none observed |
| 143.1 | an adopted repository gets the knowledge-pack pattern | none observed |
| 144.1 | the EGM knowledge base reviews a 7.3 planning set | none observed |
| 146.1 | the ticket store is read in process without its lock | none observed |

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
python scripts/bmad_tea_playwright.py --project pyforge-marshal
python scripts/bmad_tea_playwright.py --all
python scripts/bmad_tea_playwright.py --project pyforge-marshal --check
python scripts/bmad_tea_playwright.py --all --check
```

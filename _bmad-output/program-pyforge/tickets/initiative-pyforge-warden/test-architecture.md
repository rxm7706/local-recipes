---
title: "Test Architecture — pyforge-warden"
type: test-architecture
generator: bmad_tea_playwright.py
generator_version: 3.0.0
status: generated
station: warden
source_fingerprint: a1347bf43212dc16
story_count: 105
test_file_count: 97
coverage_target_unit: ">=80%"
coverage_target_integration: ">=70%"
---

# Test Architecture — PyForge Warden

This document is **machine-generated** by `bmad_tea_playwright.py` (v3.0.0). Do not hand-edit; re-run the generator after tickets or tests change.

## Executive Summary

- **Station:** `pyforge-warden`
- **Source:** the initiative's ticket tree (`pyforge.core.ticket_tree`), and each ticket's declared surface
- **Stories parsed:** 105
- **Epics parsed:** 39
- **Test files inventoried:** 97 under `src/shared/packages/pyforge-warden/tests/`
- **Frameworks:** pytest (unit/integration/meta) + Playwright where present
- **Coverage targets:** unit ≥80%, integration ≥70% (gated by Story 19.3)
- **Source fingerprint:** `a1347bf43212dc16`

## Risk Assessment

### High-risk epics

- Epic 15: SAST joins as an optional plugin: opengrep with estate-owned rules (spec-pyforge-warden WARDEN-CAP-25)

### Medium-risk epics

- Epic 1: Spine + PyPI engine (walking skeleton)
- Epic 2: The conda/pixi source-manifest wedge
- Epic 3: Policy control + auditable waivers + warn-only
- Epic 4: Machine contract + CycloneDX SBOM
- Epic 5: Fleet-readiness & adoption on-ramp
- Epic 6: Multi-axis expansion — license, currency, KEV/EPSS & adoption (added 2026-07-15; re-baselined 2026-07-16, D12)
- Epic 7: One provenance trail, one eligibility answer
- Epic 8: A web face for the compliance factory
- Epic 9: PR-gate hook specs; scanners are plugins
- Epic 10: Warden owns its skill, persona, and one portal job
- Epic 11: Two advisory lenses beside the gate
- Epic 12: A promotion gate that has seen what it ships
- Epic 13: The TEA advisory reviews the diff from the remote-tracking ref (spec-pyforge-warden WARDEN-CAP-23)
- Epic 14: The fix-PR actuator finishes the fix on the estate's repos (spec-pyforge-warden WARDEN-CAP-24)
- Epic 16: Warden scans the enterprise fleet, one verdict per repo (spec-pyforge-warden WARDEN-CAP-26)
- Epic 17: Phase 4+5 of the deferral burn-down: warden's open medium and low deferrals
- Epic 18: The leak guard keeps the fleet target private, not the organisation's public name (fix under spec-pyforge-warden WARDEN-CAP-26)
- Epic 19: The warden PRD's FR arrows name the capabilities the Spec carries
- Epic 20: The warden Spec's capability text is whole again, and its NFRs get an owner (spec-one-chain-per-station CHNSTN-CAP-5 amended, CAP-3)
- Epic 21: Warden's planning artifacts fit the one-chain shape (spec-one-chain-per-station CHNSTN-CAP-11)
- Epic 23: The archived warden Dreams live in one archive home (spec-one-chain-per-station:CHNSTN-CAP-11)
- Epic 24: The absorbed warden Spec folders live in one archive home (spec-one-chain-per-station:CHNSTN-CAP-11)
- Epic 27: Warden's live-tree readers run as their own half (relay of spec-pyforge-steward:STEWRD-CAP-175; decision D2)
- Epic 26: Warden's public contract is one companion, held by a test (spec-pyforge-warden WARDEN-CAP-28; decision D1)
- Epic 25: The warden chain says what the code does (cutover readiness 2026-11-10; spec-pyforge-warden WARDEN-CAP-27, WARDEN-CAP-29; decisions D4 and D6)
- Epic 28: The upload and the job views answer only to the warden role (spec-pyforge-warden WARDEN-CAP-16)
- Epic 29: The web face and the actuator fail honestly and leave nothing behind (spec-pyforge-warden WARDEN-CAP-12, WARDEN-CAP-16, WARDEN-CAP-17, WARDEN-CAP-24, WARDEN-CAP-29)
- Epic 30: Warden's verdict takes its exit codes from the declaration (spec-pyforge-steward:STEWRD-CAP-184)
- Epic 31: A tag of another spine is written qualified (spec-one-chain-per-station:CHNSTN-CAP-9)
- Epic 32: Warden's verbs take both spellings for JSON (spec-pyforge-steward:STEWRD-CAP-185)
- Epic 34: The fix-PR solver's pixi range follows the estate to 0.85 (spec-pyforge-warden WARDEN-CAP-12)
- Epic 35: The sample's accepted warden findings are fixed (spec-pyforge-warden WARDEN-CAP-29)
- Epic 36: Warden discovers the PyPI manifests (spec-pyforge-warden WARDEN-CAP-2)
- Epic 37: The deferral burn-down closes what is done and fixes what is small
- Epic 38: A Cursor pilot burns down four small warden rows under the new gates
- Epic 39: Warden's converted history passes v7's rules (spec-pyforge-steward:STEWRD-CAP-200)
- Epic 40: Warden's TEA advisory runs the skill (WARDEN-REQ-51)

### Low-risk epics

- Epic 33: Warden's self-check is not called doctor (spec-pyforge-warden WARDEN-CAP-8)

## Test Inventory

| Relative path | Level | Linked stories |
|---------------|-------|----------------|
| `src/shared/packages/pyforge-warden/tests/integration/test_axis_producer_ceiling.py` | integration | none observed |
| `src/shared/packages/pyforge-warden/tests/integration/test_baseline_grandfathering.py` | integration | none observed |
| `src/shared/packages/pyforge-warden/tests/integration/test_corpus_determinism.py` | integration | none observed |
| `src/shared/packages/pyforge-warden/tests/integration/test_corpus_egress_counter.py` | integration | none observed |
| `src/shared/packages/pyforge-warden/tests/integration/test_corpus_regression.py` | integration | none observed |
| `src/shared/packages/pyforge-warden/tests/integration/test_doctor.py` | integration | 33.1, 33.2 |
| `src/shared/packages/pyforge-warden/tests/integration/test_dogfood.py` | integration | none observed |
| `src/shared/packages/pyforge-warden/tests/integration/test_engine_parallelism.py` | integration | none observed |
| `src/shared/packages/pyforge-warden/tests/integration/test_epss_enrichment.py` | integration | none observed |
| `src/shared/packages/pyforge-warden/tests/integration/test_extraction_oracle.py` | integration | none observed |
| `src/shared/packages/pyforge-warden/tests/integration/test_fix_pr_actuator.py` | integration | none observed |
| `src/shared/packages/pyforge-warden/tests/integration/test_fix_solver_real_pixi.py` | integration | 27.1 |
| `src/shared/packages/pyforge-warden/tests/integration/test_kev_enrichment.py` | integration | none observed |
| `src/shared/packages/pyforge-warden/tests/integration/test_lockfile_oracle.py` | integration | none observed |
| `src/shared/packages/pyforge-warden/tests/integration/test_osv_engine.py` | integration | none observed |
| `src/shared/packages/pyforge-warden/tests/integration/test_osv_offline_db_spike.py` | integration | none observed |
| `src/shared/packages/pyforge-warden/tests/integration/test_perf_overhead.py` | integration | none observed |
| `src/shared/packages/pyforge-warden/tests/integration/test_pixi_lock_environment_scope.py` | integration | 27.1 |
| `src/shared/packages/pyforge-warden/tests/integration/test_report_schema.py` | integration | none observed |
| `src/shared/packages/pyforge-warden/tests/integration/test_sbom_schema.py` | integration | none observed |
| `src/shared/packages/pyforge-warden/tests/integration/test_scan_harness.py` | integration | none observed |
| `src/shared/packages/pyforge-warden/tests/meta/test_capability_proof_map.py` | meta | 26.2 |
| `src/shared/packages/pyforge-warden/tests/meta/test_contract_surface.py` | meta | 26.3 |
| `src/shared/packages/pyforge-warden/tests/meta/test_engine_version_range_sync.py` | meta | 27.1, 34.1 |
| `src/shared/packages/pyforge-warden/tests/meta/test_extract_no_execution.py` | meta | none observed |
| `src/shared/packages/pyforge-warden/tests/meta/test_json_output_spellings.py` | meta | none observed |
| `src/shared/packages/pyforge-warden/tests/meta/test_live_tree_marker.py` | meta | 27.1 |
| `src/shared/packages/pyforge-warden/tests/meta/test_pixi_range_floor_matches_workspace.py` | meta | 27.1 |
| `src/shared/packages/pyforge-warden/tests/meta/test_portal_audit_start_get.py` | meta | 27.1 |
| `src/shared/packages/pyforge-warden/tests/meta/test_pr_gate_plugin_registration.py` | meta | none observed |
| `src/shared/packages/pyforge-warden/tests/meta/test_public_contract.py` | meta | 26.1 |
| `src/shared/packages/pyforge-warden/tests/meta/test_skf_domain_skill.py` | meta | 27.1, 33.3 |
| `src/shared/packages/pyforge-warden/tests/meta/test_socket_deny_alive.py` | meta | none observed |
| `src/shared/packages/pyforge-warden/tests/meta/test_station_persona.py` | meta | 27.1 |
| `src/shared/packages/pyforge-warden/tests/meta/test_subprocess_sole_site.py` | meta | none observed |
| `src/shared/packages/pyforge-warden/tests/meta/test_verdict_reads_the_exit_declaration.py` | meta | 30.1 |
| `src/shared/packages/pyforge-warden/tests/meta/test_verdict_sole_ownership.py` | meta | none observed |
| `src/shared/packages/pyforge-warden/tests/unit/test_actuator.py` | unit | 29.1 |
| `src/shared/packages/pyforge-warden/tests/unit/test_actuator_draft_pr_estate.py` | unit | none observed |
| `src/shared/packages/pyforge-warden/tests/unit/test_actuator_github_client.py` | unit | 29.1 |
| `src/shared/packages/pyforge-warden/tests/unit/test_actuator_require_manifest_fix.py` | unit | none observed |
| `src/shared/packages/pyforge-warden/tests/unit/test_advisory_lenses.py` | unit | none observed |
| `src/shared/packages/pyforge-warden/tests/unit/test_cli_bypass.py` | unit | none observed |
| `src/shared/packages/pyforge-warden/tests/unit/test_cli_doctor.py` | unit | 33.1, 33.2, 38.1 |
| `src/shared/packages/pyforge-warden/tests/unit/test_cli_fix_target_candidates.py` | unit | none observed |
| `src/shared/packages/pyforge-warden/tests/unit/test_cli_sbom.py` | unit | none observed |
| `src/shared/packages/pyforge-warden/tests/unit/test_config.py` | unit | 38.1 |
| `src/shared/packages/pyforge-warden/tests/unit/test_config_currency_policy_share.py` | unit | 38.1 |
| `src/shared/packages/pyforge-warden/tests/unit/test_currency.py` | unit | 27.1 |
| `src/shared/packages/pyforge-warden/tests/unit/test_currency_cfe_parity.py` | unit | 27.1 |
| `src/shared/packages/pyforge-warden/tests/unit/test_default_warden_without_checkmarx.py` | unit | none observed |
| `src/shared/packages/pyforge-warden/tests/unit/test_discovery_extract_cli.py` | unit | none observed |
| `src/shared/packages/pyforge-warden/tests/unit/test_eligibility.py` | unit | none observed |
| `src/shared/packages/pyforge-warden/tests/unit/test_eligibility_rederive.py` | unit | none observed |
| `src/shared/packages/pyforge-warden/tests/unit/test_eligibility_sbom.py` | unit | none observed |
| `src/shared/packages/pyforge-warden/tests/unit/test_engine_env_deptry.py` | unit | 34.1, 35.1 |
| `src/shared/packages/pyforge-warden/tests/unit/test_engine_version_argv.py` | unit | 38.1 |
| `src/shared/packages/pyforge-warden/tests/unit/test_environment_yml_extractor.py` | unit | none observed |
| `src/shared/packages/pyforge-warden/tests/unit/test_feeds.py` | unit | none observed |
| `src/shared/packages/pyforge-warden/tests/unit/test_fix_solver_seam.py` | unit | none observed |
| `src/shared/packages/pyforge-warden/tests/unit/test_fix_target_resolution.py` | unit | none observed |
| `src/shared/packages/pyforge-warden/tests/unit/test_fleet_github_graphql.py` | unit | none observed |
| `src/shared/packages/pyforge-warden/tests/unit/test_fleet_github_rest.py` | unit | none observed |
| `src/shared/packages/pyforge-warden/tests/unit/test_hooks.py` | unit | none observed |
| `src/shared/packages/pyforge-warden/tests/unit/test_hygiene.py` | unit | 37.2 |
| `src/shared/packages/pyforge-warden/tests/unit/test_identity.py` | unit | none observed |
| `src/shared/packages/pyforge-warden/tests/unit/test_interfaces_and_null_engine.py` | unit | none observed |
| `src/shared/packages/pyforge-warden/tests/unit/test_inventory.py` | unit | none observed |
| `src/shared/packages/pyforge-warden/tests/unit/test_license.py` | unit | none observed |
| `src/shared/packages/pyforge-warden/tests/unit/test_lockfiles_extractor.py` | unit | none observed |
| `src/shared/packages/pyforge-warden/tests/unit/test_manifest_edit.py` | unit | none observed |
| `src/shared/packages/pyforge-warden/tests/unit/test_manifest_fixup.py` | unit | none observed |
| `src/shared/packages/pyforge-warden/tests/unit/test_manifest_locations.py` | unit | none observed |
| `src/shared/packages/pyforge-warden/tests/unit/test_mapping.py` | unit | none observed |
| `src/shared/packages/pyforge-warden/tests/unit/test_meta_v0_extractor.py` | unit | none observed |
| `src/shared/packages/pyforge-warden/tests/unit/test_models.py` | unit | none observed |
| `src/shared/packages/pyforge-warden/tests/unit/test_non_python_lockfiles.py` | unit | 29.1, 37.2 |
| `src/shared/packages/pyforge-warden/tests/unit/test_osv_engine_exit_codes.py` | unit | none observed |
| `src/shared/packages/pyforge-warden/tests/unit/test_pixi_extractor.py` | unit | none observed |
| `src/shared/packages/pyforge-warden/tests/unit/test_pixi_lock_trust_boundary.py` | unit | 35.1 |
| `src/shared/packages/pyforge-warden/tests/unit/test_pypi_manifests.py` | unit | 36.1, 37.2 |
| `src/shared/packages/pyforge-warden/tests/unit/test_recipe_v1_extractor.py` | unit | none observed |
| `src/shared/packages/pyforge-warden/tests/unit/test_refresh_endoflife_feed.py` | unit | none observed |
| `src/shared/packages/pyforge-warden/tests/unit/test_refresh_epss_feed.py` | unit | none observed |
| `src/shared/packages/pyforge-warden/tests/unit/test_refresh_kev_feed.py` | unit | none observed |
| `src/shared/packages/pyforge-warden/tests/unit/test_report.py` | unit | 38.1 |
| `src/shared/packages/pyforge-warden/tests/unit/test_report_warn_as_error.py` | unit | 38.1 |
| `src/shared/packages/pyforge-warden/tests/unit/test_sast_opengrep.py` | unit | none observed |
| `src/shared/packages/pyforge-warden/tests/unit/test_sbom.py` | unit | none observed |
| `src/shared/packages/pyforge-warden/tests/unit/test_scanner_plugins.py` | unit | none observed |
| `src/shared/packages/pyforge-warden/tests/unit/test_smoke.py` | unit | none observed |
| `src/shared/packages/pyforge-warden/tests/unit/test_sources.py` | unit | none observed |
| `src/shared/packages/pyforge-warden/tests/unit/test_tea_advisory.py` | unit | none observed |
| `src/shared/packages/pyforge-warden/tests/unit/test_verdict.py` | unit | none observed |
| `src/shared/packages/pyforge-warden/tests/unit/test_vuln.py` | unit | none observed |
| `src/shared/packages/pyforge-warden/tests/unit/test_waiver.py` | unit | 38.1 |
| `src/shared/packages/pyforge-warden/tests/unit/test_waiver_duplicate_key.py` | unit | 38.1 |

## Story Coverage Matrix

| Story | Title | Linked test files |
|-------|-------|-------------------|
| 1.1 | Frozen contract, verdict lattice & projection-safety (C0a) | none observed |
| 1.2 | Interfaces, null engine, regression harness & socket-deny (C0c) | none observed |
| 1.3 | deptry as the first engine (hygiene findings) | none observed |
| 1.4 | OSV-DB offline provisioning spike (decision + fixture DB) | none observed |
| 1.5 | osv-scanner as the second engine (vulnerability findings) | none observed |
| 1.6 | Severity gate + verdict composition end-to-end | none observed |
| 1.7 | Typed errors & the no-scan guard (the fail-closed net) | none observed |
| 1.8 | Human & machine report renderers | none observed |
| 1.9 | Manifest discovery, deterministic selection & the resolved scan set (FR1) | none observed |
| 2.1 | conda→pypi map + the ecosystem-identity predicate | none observed |
| 2.2 | Non-rendering extraction (common case) + differential-oracle | none observed |
| 2.3 | The full supported-construct matrix (ratcheted) | none observed |
| 2.4 | Honest split coverage + the indeterminate producer (C0b) | none observed |
| 2.5 | Name-level CVE tier + stale-DB + cross-ecosystem non-merge | none observed |
| 2.6 | Lockfile extraction — the locked-closure vuln hero path (split from 2.1, 2026... | none observed |
| 3.1 | Configurable policy (the ConfigLoader) | none observed |
| 3.2 | Auditable expiring waivers | none observed |
| 3.3 | Waiver expiry + warn-only adoption on-ramp | none observed |
| 4.1 | CycloneDX SBOM emission | none observed |
| 5.1 | Actionable diagnostics & safe-by-default posture | none observed |
| 5.2 | Fleet-scale validation + corpus/oracle maturation | none observed |
| 6.1 | The versioned `ComplianceReport` schema amendment | none observed |
| 6.2 | License axis producer + gate flags (Axis 3) | none observed |
| 6.3 | Currency axis producer + gate flags (Axis 4) | none observed |
| 6.4 | KEV feed provisioning, enrichment & the `--fail-on-kev` gate | none observed |
| 6.5 | Two-mode policy integration (unconfigured visibility + flag-activated gating) | none observed |
| 6.6 | Engine version-range pinning (the distribution gate) | none observed |
| 6.7 | EPSS feed + the `--min-epss` gate | none observed |
| 6.8 | Baseline & grandfathering (gate new findings only) | none observed |
| 6.9 | Fix-PR actuator (opt-in remediation PRs) | none observed |
| 6.10 | Amendment design spike — finding-ID families, verdict encoding, rung-discrimi... | none observed |
| 7.1 | SourceContract adapters + the identity API | none observed |
| 7.2 | The eligibility union carries its provenance | none observed |
| 7.3 | CycloneDX out, the corpus in | none observed |
| 8.1 | Upload runs the real engines, async | none observed |
| 8.2 | Results render with derived progress | none observed |
| 9.1 | Warden publishes the PR-gate hook book | none observed |
| 9.2 | Current scanners become optional plugins | none observed |
| 9.3 | Default Warden stays green without Checkmarx | none observed |
| 10.1 | SKF domain skill and BMAD persona for warden | none observed |
| 10.2 | First portal slice — start/get one audit | none observed |
| 11.1 | `bmad-os-review-pr` and `findings-triage` are warden-wielded advisory lenses | none observed |
| 11.2 | `tea-test-review` is a warden advisory finding | none observed |
| 11.3 | The TEA advisory spawns through `engines.py`, like every other subprocess | none observed |
| 12.1 | Regression test — the promotion verifier's clean-only refusal cannot be remov... | none observed |
| 12.2 | Environment-scoped lockfile extraction | none observed |
| 12.3 | The promotion scans the shipped closure | none observed |
| 12.4 | The offline OSV database is provisioned in CI | none observed |
| 12.5 | The verdict is honest and specific | none observed |
| 12.6 | Deploy gates on the verdict — preserve the clean-only promotion gate | none observed |
| 13.1 | The TEA advisory diffs from the remote-tracking ref | none observed |
| 13.2 | A TEA skip on a missing ref reaches the report | none observed |
| 14.1 | The actuator resolves the lowest OSV-fixed release the estate's solver accepts | none observed |
| 14.2 | The actuator edits the manifest and re-solves the lock in a throwaway copy | none observed |
| 14.3 | The actuator opens the fix as a draft PR on an estate repo | none observed |
| 14.4 | The default solver shares the manifest edit path and is bounded | none observed |
| 15.1 | Opengrep is an optional SAST scanner that informs, never publishes, the verdict | none observed |
| 15.2 | Opengrep runs estate-authored rules, and its offline flags are pinned by test | none observed |
| 16.1 | Warden inventories an operator-designated GitHub organisation's repos | none observed |
| 16.2 | A fleet run scans each inventoried repo, one verdict per repo | none observed |
| 16.3 | Each fleet fix waits in a proposal queue for operator approval | none observed |
| 16.4 | Non-Python lockfiles scan through osv-scanner's own parsers | none observed |
| 16.5 | Warden inventories the items of the operator-designated GitHub Projects | none observed |
| 16.6 | Fleet approve re-solves and delivers the fix it queued | none observed |
| 16.7 | A fleet run is time-bounded, and an approval re-scans before it opens | none observed |
| 16.8 | The fleet worker scans non-Python lockfiles against provisioned offline DBs | none observed |
| 16.9 | A non-Python repo's license and currency rows report what ran | none observed |
| 16.10 | The fleet export carries each repo's head_sha | none observed |
| 17.1 | Eligibility records its policy, and warden's other open deferrals close | none observed |
| 18.1 | The leak guard forbids the listed terms everywhere and the organisation's nam... | none observed |
| 19.1 | Every warden PRD FR arrow names the Spec capability that realizes it | none observed |
| 20.1 | The warden Spec's fold-cut capability text is restored | none observed |
| 20.2 | Every warden NFR names the capabilities it bounds | none observed |
| 21.1 | Warden's archived compliance-gates Spec folder moves to the archive home | none observed |
| 23.1 | Warden's four archived Dreams leave the live tree | none observed |
| 24.1 | Warden's absorbed Spec folders move to the archive home | none observed |
| 25.1 | The warden Spec's capabilities, constraints and companions say what the code ... | none observed |
| 25.2 | The warden PRD, spine, brief and epics follow the Spec, and the chain closes | none observed |
| 25.3 | The warden package points at the live Spec | none observed |
| 25.4 | Every open warden deferral is re-verified and carries a severity and an owner | none observed |
| 26.1 | Warden's public contract is one companion, and a test holds the code to it | `src/shared/packages/pyforge-warden/tests/meta/test_public_contract.py` |
| 26.2 | Every warden capability names the test modules that prove it | `src/shared/packages/pyforge-warden/tests/meta/test_capability_proof_map.py` |
| 26.3 | The contract names what other code imports, where each capability lives, and ... | `src/shared/packages/pyforge-warden/tests/meta/test_contract_surface.py` |
| 27.1 | Warden's live-tree readers run as their own half | `src/shared/packages/pyforge-warden/tests/integration/test_fix_solver_real_pixi.py`, `src/shared/packages/pyforge-warden/tests/integration/test_pixi_lock_environment_scope.py`, `src/shared/packages/pyforge-warden/tests/meta/test_engine_version_range_sync.py`, `src/shared/packages/pyforge-warden/tests/meta/test_live_tree_marker.py`, `src/shared/packages/pyforge-warden/tests/meta/test_pixi_range_floor_matches_workspace.py`, `src/shared/packages/pyforge-warden/tests/meta/test_portal_audit_start_get.py`, `src/shared/packages/pyforge-warden/tests/meta/test_skf_domain_skill.py`, `src/shared/packages/pyforge-warden/tests/meta/test_station_persona.py`, `src/shared/packages/pyforge-warden/tests/unit/test_currency.py`, `src/shared/packages/pyforge-warden/tests/unit/test_currency_cfe_parity.py` |
| 28.1 | The upload and the job views answer only to the warden role | none observed |
| 29.1 | An unscannable upload fails, and the web face and the actuator leave nothing ... | `src/shared/packages/pyforge-warden/tests/unit/test_actuator.py`, `src/shared/packages/pyforge-warden/tests/unit/test_actuator_github_client.py`, `src/shared/packages/pyforge-warden/tests/unit/test_non_python_lockfiles.py` |
| 30.1 | Warden's verdict takes its exit codes from the declaration | `src/shared/packages/pyforge-warden/tests/meta/test_verdict_reads_the_exit_declaration.py` |
| 31.1 | Warden's source cites the suite spine's decisions qualified | none observed |
| 32.1 | Warden's verbs take both spellings for JSON | none observed |
| 33.1 | Warden's self-check is --self-check, and --doctor is its old spelling | `src/shared/packages/pyforge-warden/tests/integration/test_doctor.py`, `src/shared/packages/pyforge-warden/tests/unit/test_cli_doctor.py` |
| 33.2 | Warden's --doctor is gone, and --self-check is the one spelling | `src/shared/packages/pyforge-warden/tests/integration/test_doctor.py`, `src/shared/packages/pyforge-warden/tests/unit/test_cli_doctor.py` |
| 33.3 | The warden station skill documents --self-check | `src/shared/packages/pyforge-warden/tests/meta/test_skf_domain_skill.py` |
| 33.4 | The warden station skill cites the schema's urn and the parser's prog | none observed |
| 34.1 | The fix-PR solver admits pixi 0.85 | `src/shared/packages/pyforge-warden/tests/meta/test_engine_version_range_sync.py`, `src/shared/packages/pyforge-warden/tests/unit/test_engine_env_deptry.py` |
| 35.1 | The fleet clone and solver run inside a stated trust boundary | `src/shared/packages/pyforge-warden/tests/unit/test_engine_env_deptry.py`, `src/shared/packages/pyforge-warden/tests/unit/test_pixi_lock_trust_boundary.py` |
| 35.2 | A vanished or renamed repository goes inactive in the fleet inventory | none observed |
| 35.3 | Warden's epics, skill test and skill description say what is true | none observed |
| 36.1 | Warden discovers requirements.txt and the PyPI lockfiles | `src/shared/packages/pyforge-warden/tests/unit/test_pypi_manifests.py` |
| 37.1 | the ledger closes the rows the burn-down found done | none observed |
| 37.2 | the burn-down's quick fixes | `src/shared/packages/pyforge-warden/tests/unit/test_hygiene.py`, `src/shared/packages/pyforge-warden/tests/unit/test_non_python_lockfiles.py`, `src/shared/packages/pyforge-warden/tests/unit/test_pypi_manifests.py` |
| 38.1 | the Cursor pilot's four warden fixes | `src/shared/packages/pyforge-warden/tests/unit/test_cli_doctor.py`, `src/shared/packages/pyforge-warden/tests/unit/test_config.py`, `src/shared/packages/pyforge-warden/tests/unit/test_config_currency_policy_share.py`, `src/shared/packages/pyforge-warden/tests/unit/test_engine_version_argv.py`, `src/shared/packages/pyforge-warden/tests/unit/test_report.py`, `src/shared/packages/pyforge-warden/tests/unit/test_report_warn_as_error.py`, `src/shared/packages/pyforge-warden/tests/unit/test_waiver.py`, `src/shared/packages/pyforge-warden/tests/unit/test_waiver_duplicate_key.py` |
| 39.1 | warden's requirement lines pass spec lint, each changed through bmad-agent-po | none observed |
| 39.2 | warden's plans and entries pass the ticket trace | none observed |
| 40.1 | the TEA advisory runs the skill through a runner the operator names | none observed |
| 40.2 | the TEA advisory starts nothing while its flag is off | none observed |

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
python scripts/bmad_tea_playwright.py --project pyforge-warden
python scripts/bmad_tea_playwright.py --all
python scripts/bmad_tea_playwright.py --project pyforge-warden --check
python scripts/bmad_tea_playwright.py --all --check
```

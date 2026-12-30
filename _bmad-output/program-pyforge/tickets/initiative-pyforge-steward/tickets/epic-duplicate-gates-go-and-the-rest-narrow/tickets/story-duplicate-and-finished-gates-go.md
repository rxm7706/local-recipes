---
id: 1
type: story
title: "duplicate and finished gates go"
parent: epic-duplicate-gates-go-and-the-rest-narrow
covers: [STEWRD-CAP-223]
after: []
refined: true
hitl: true
risk: medium
flag:
  key: pyforge.steward.narrowed_gates
  provider: openfeature-file
  default: {production: on, staging: on, dev: on}
  scope: global
  fallback: "the duplicate and finished gates still run"
  cleanup: permanent, no cleanup clock (decision 1 of 2026-12-29)
context: ["docs/dreams/pyforge-steward.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-duplicate-gates-go-and-the-rest-narrow/epic-duplicate-gates-go-and-the-rest-narrow.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/capabilities-pyforge-steward/capabilities-pyforge-steward.md"]
surface: ["src/shared/packages/pyforge-steward/**", "scripts/**", "tests/scripts/**", "pixi.toml", ".github/workflows/**", "docs/governance/**", "src/platform/config/flags.json", "src/platform/config/flag-overlays.json", "src/shared/packages/pyforge-atlas/tests/**", "src/shared/packages/pyforge-doctor/tests/**", "src/shared/packages/pyforge-herald/tests/**", "src/shared/packages/pyforge-marshal/tests/**", "src/shared/packages/pyforge-mason/tests/**", "src/shared/packages/pyforge-scribe/tests/**", "src/shared/packages/pyforge-warden/tests/**", "src/platform/tests/**", "src/platform/pyproject.toml", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/test-architecture.md"]
---

# duplicate and finished gates go

## Description

Each duplicate or finished steward gate is removed, and no remaining caller still invokes it. This Story goes before gate switches.

A removed check that still has a caller leaves a silent hole, so this is medium risk.

## Requirements

- **STEWRD-CAP-223 — requirements check:** `scripts/platform_ci_test_requirements_check.py` shall no longer run.
- **STEWRD-CAP-223 — citation fold:** `scripts/cap_citation_check.py` shall fold into `scripts/ad_citation_check.py`.
- **STEWRD-CAP-223 — names fold:** `scripts/older_skill_name_check.py` shall fold into `scripts/canonical_names_check.py`.
- **STEWRD-CAP-223 — names file:** The BMAD v6 skill names `bmad-build-auto`, `bmad-dev-auto`, `bmad-quick-dev`, `bmad-sprint-planning`, `bmad-create-epics-and-stories`, `bmad-create-story`, `bmad-spec` and `bmad-architecture` shall join `docs/governance/canonical-names.toml`.
- **STEWRD-CAP-223 — docs lanes:** The `docs-map-render-test` and `docs-gen-test` lanes shall no longer run.
- **STEWRD-CAP-223 — squash:** The `gh-pr-merge-squash` denial shall stay until the operator lands the hook patch.
- **STEWRD-CAP-223 — freeze test:** `tests/scripts/test_agents_md_holds_no_planning_freeze_line.py` shall no longer run.
- **STEWRD-CAP-223 — spent scripts test:** `tests/scripts/test_spent_bmad_v7_scripts_have_left.py` shall no longer run.
- **STEWRD-CAP-223 — execution-branch finished cases:** The finished-move cases of `tests/scripts/test_bmad_v7_execution_branch_page.py` shall no longer run.
- **STEWRD-CAP-223 — execution-branch living cases:** `tests/scripts/test_bmad_v7_execution_branch_page.py` also tests the living how-to page `docs/how-to/build-a-story-on-the-bmad-v7-execution-branch.md`, and those living how-to cases shall stay.
- **STEWRD-CAP-223 — import guard atlas:** The `src/platform` import-guard copy in `src/shared/packages/pyforge-atlas/tests/meta/test_skf_skill_and_persona.py` shall go.
- **STEWRD-CAP-223 — import guard doctor pulse:** The `src/platform` import-guard copy in `src/shared/packages/pyforge-doctor/tests/meta/test_portal_fleet_pulse.py` shall go.
- **STEWRD-CAP-223 — import guard doctor skill:** The `src/platform` import-guard copy in `src/shared/packages/pyforge-doctor/tests/meta/test_skf_domain_skill.py` shall go.
- **STEWRD-CAP-223 — import guard doctor persona:** The `src/platform` import-guard copy in `src/shared/packages/pyforge-doctor/tests/meta/test_station_persona.py` shall go.
- **STEWRD-CAP-223 — import guard herald:** The `src/platform` import-guard copy in `src/shared/packages/pyforge-herald/tests/meta/test_skf_skill_and_persona.py` shall go.
- **STEWRD-CAP-223 — import guard marshal homes:** The `src/platform` import-guard copy in `src/shared/packages/pyforge-marshal/tests/meta/test_27_2_portal_loop_homes.py` shall go.
- **STEWRD-CAP-223 — import guard marshal skill:** The `src/platform` import-guard copy in `src/shared/packages/pyforge-marshal/tests/meta/test_skf_domain_skill.py` shall go.
- **STEWRD-CAP-223 — import guard marshal persona:** The `src/platform` import-guard copy in `src/shared/packages/pyforge-marshal/tests/meta/test_station_persona.py` shall go.
- **STEWRD-CAP-223 — import guard mason persona:** The `src/platform` import-guard copy in `src/shared/packages/pyforge-mason/tests/meta/test_persona_consults_cfe.py` shall go.
- **STEWRD-CAP-223 — import guard mason diagnose:** The `src/platform` import-guard copy in `src/shared/packages/pyforge-mason/tests/meta/test_portal_last_diagnose.py` shall go.
- **STEWRD-CAP-223 — import guard mason skill:** The `src/platform` import-guard copy in `src/shared/packages/pyforge-mason/tests/meta/test_skf_mason_skill.py` shall go.
- **STEWRD-CAP-223 — import guard scribe portal:** The `src/platform` import-guard copy in `src/shared/packages/pyforge-scribe/tests/meta/test_first_portal_slice.py` shall go.
- **STEWRD-CAP-223 — import guard scribe skill:** The `src/platform` import-guard copy in `src/shared/packages/pyforge-scribe/tests/meta/test_skf_skill_ownership.py` shall go.
- **STEWRD-CAP-223 — import guard scribe persona:** The `src/platform` import-guard copy in `src/shared/packages/pyforge-scribe/tests/meta/test_station_persona.py` shall go.
- **STEWRD-CAP-223 — import guard steward portal:** The `src/platform` import-guard copy in `src/shared/packages/pyforge-steward/tests/meta/test_first_portal_slice_provision_list.py` shall go.
- **STEWRD-CAP-223 — import guard steward skills:** The `src/platform` import-guard copy in `src/shared/packages/pyforge-steward/tests/meta/test_skf_domain_skills.py` shall go.
- **STEWRD-CAP-223 — import guard steward skill:** The `src/platform` import-guard copy in `src/shared/packages/pyforge-steward/tests/meta/test_skf_steward_skill.py` shall go.
- **STEWRD-CAP-223 — import guard steward persona:** The `src/platform` import-guard copy in `src/shared/packages/pyforge-steward/tests/meta/test_station_persona.py` shall go.
- **STEWRD-CAP-223 — import guard steward steward-persona:** The `src/platform` import-guard copy in `src/shared/packages/pyforge-steward/tests/meta/test_steward_persona.py` shall go.
- **STEWRD-CAP-223 — import guard warden portal:** The `src/platform` import-guard copy in `src/shared/packages/pyforge-warden/tests/meta/test_portal_audit_start_get.py` shall go.
- **STEWRD-CAP-223 — import guard warden skill:** The `src/platform` import-guard copy in `src/shared/packages/pyforge-warden/tests/meta/test_skf_domain_skill.py` shall go.
- **STEWRD-CAP-223 — import guard warden persona:** The `src/platform` import-guard copy in `src/shared/packages/pyforge-warden/tests/meta/test_station_persona.py` shall go.
- **STEWRD-CAP-223 — import guard kept:** The canonical guard `src/shared/packages/pyforge-steward/tests/meta/test_object_store_seam_boundaries.py` shall stay.
- **STEWRD-CAP-223 — platform contract:** `src/platform/tests/meta/test_no_pyforge_import.py` shall stay as the platform contract.
- **STEWRD-CAP-223 — retro guard atlas:** The CFE retro-guard copy in `src/shared/packages/pyforge-atlas/tests/meta/test_skf_skill_and_persona.py` shall go.
- **STEWRD-CAP-223 — retro guard marshal:** The CFE retro-guard copy in `src/shared/packages/pyforge-marshal/tests/meta/test_skf_domain_skill.py` shall go.
- **STEWRD-CAP-223 — retro guard steward:** The CFE retro-guard copy in `src/shared/packages/pyforge-steward/tests/meta/test_skf_steward_skill.py` shall go.
- **STEWRD-CAP-223 — retro guard mason:** Mason's three CFE retro-guard copies in `src/shared/packages/pyforge-mason/tests/meta/test_persona_consults_cfe.py`, `src/shared/packages/pyforge-mason/tests/meta/test_skf_mason_skill.py` and `src/shared/packages/pyforge-mason/tests/meta/test_portal_last_diagnose.py` shall stay with mason Story 54.1.
- **STEWRD-CAP-223 — live cap citation:** The live-tree pass in `tests/scripts/test_cap_citation_check.py` shall go.
- **STEWRD-CAP-223 — live older skill name:** The live-tree pass in `tests/scripts/test_older_skill_name_check.py` shall go.
- **STEWRD-CAP-223 — live failure catalog:** The live-tree pass in `tests/scripts/test_failure_catalog_check.py` shall go.
- **STEWRD-CAP-223 — live flag gate:** The live-tree pass in `tests/scripts/test_flag_gate_check.py` shall go.
- **STEWRD-CAP-223 — live governance currency:** The live-tree pass in `tests/scripts/test_governance_currency_check.py` shall go.
- **STEWRD-CAP-223 — live llms full:** The live-tree pass in `tests/scripts/test_llms_full_check.py` shall go.
- **STEWRD-CAP-223 — live lock parity:** The live-tree pass in `tests/scripts/test_lock_parity_check.py` shall go.
- **STEWRD-CAP-223 — live memlog fidelity:** The live-tree pass in `tests/scripts/test_memlog_fidelity_check.py` shall go.
- **STEWRD-CAP-223 — live mint lint:** The live-tree pass in `tests/scripts/test_mint_lint_check.py` shall go.
- **STEWRD-CAP-223 — live pixi version:** The live-tree pass in `tests/scripts/test_pixi_version_check.py` shall go.
- **STEWRD-CAP-223 — live platform requirements:** The live-tree pass in `tests/scripts/test_platform_ci_test_requirements_check.py` shall go.
- **STEWRD-CAP-223 — live realization register:** The live-tree pass in `tests/scripts/test_realization_register_check.py` shall go.
- **STEWRD-CAP-223 — live solve group:** The live-tree pass in `tests/scripts/test_solve_group_edge_check.py` shall go.
- **STEWRD-CAP-223 — live story covers:** The live-tree pass in `tests/scripts/test_story_covers_check.py` shall go.
- **STEWRD-CAP-223 — live upstream todos:** The live-tree pass in `tests/scripts/test_upstream_todos_check.py` shall go.
- **STEWRD-CAP-223 — live v6 planning path:** The live-tree pass in `tests/scripts/test_v6_planning_path_check.py` shall go.
- **STEWRD-CAP-223 — live ci surface:** The live-tree pass in `tests/scripts/test_ci_surface_gates.py` shall go.
- **STEWRD-CAP-223 — live bmad estate:** The live-tree pass in `tests/scripts/test_bmad_estate_check.py` shall go.
- **STEWRD-CAP-223 — live pin policy:** The live-tree pass in `tests/scripts/test_pin_policy_check.py` shall go.
- **STEWRD-CAP-223 — mason CFE live tests:** The live-tree passes in `tests/scripts/test_cfe_rebuild_guard_check.py` and `tests/scripts/test_mason_cfe_surface_check.py` shall stay with mason Story 54.1.
- **STEWRD-CAP-223 — fixture tests:** The fixture tests of those detectors shall stay.
- **STEWRD-CAP-223 — caller:** IF a removed gate still has a caller, THEN the removal check shall fail and name that caller.

## Invariants & Boundaries

- Must not change: `_bmad/method/scripts/tickets.py`.
- Must not change: `src/shared/packages/pyforge-steward/tests/meta/test_object_store_seam_boundaries.py`.
- Must not change: `src/platform/tests/meta/test_no_pyforge_import.py`.
- Not in this Story: narrowing the checks that remain, which Story 246.2 carries.
- Not in this Story: the receipt step, which Story 241.3 removes.
- Not in this Story: mason CFE scripts `scripts/mason_cfe_surface_check.py` and `scripts/cfe_rebuild_guard_check.py`, which mason Story 54.1 carries.
- Not in this Story: doctor source modules.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| STEWRD-CAP-223 requirements check | detectors-ci and CI | `scripts/platform_ci_test_requirements_check.py` does not run | meta-test |
| STEWRD-CAP-223 citation fold | a planted bad citation | `scripts/ad_citation_check.py` fails | unit test |
| STEWRD-CAP-223 names fold | a planted old skill name | `scripts/canonical_names_check.py` fails | unit test |
| STEWRD-CAP-223 names file | `docs/governance/canonical-names.toml` | the eight BMAD v6 skill names are present | read-through |
| STEWRD-CAP-223 docs lanes | the preflight lane list | the two docs lanes are absent | meta-test |
| STEWRD-CAP-223 squash | the roster before the operator patch | the squash denial is still present | read-through |
| STEWRD-CAP-223 freeze test | the scripts suite | the freeze test file is absent | `tests/scripts/test_story_246_1_duplicate_and_finished_gates.py` |
| STEWRD-CAP-223 spent scripts test | the scripts suite | the spent-scripts test file is absent | `tests/scripts/test_story_246_1_duplicate_and_finished_gates.py` |
| STEWRD-CAP-223 execution-branch finished cases | `tests/scripts/test_bmad_v7_execution_branch_page.py` | the finished-move cases are absent | meta-test |
| STEWRD-CAP-223 execution-branch living cases | `docs/how-to/build-a-story-on-the-bmad-v7-execution-branch.md` | the living how-to cases still run | meta-test |
| STEWRD-CAP-223 import guard copies | the 22 named station test files | those `src/platform` import-guard copies are gone | meta-test |
| STEWRD-CAP-223 import guard kept | the steward suite | `src/shared/packages/pyforge-steward/tests/meta/test_object_store_seam_boundaries.py` still runs | meta-test |
| STEWRD-CAP-223 platform contract | the platform suite | `src/platform/tests/meta/test_no_pyforge_import.py` still runs | meta-test |
| STEWRD-CAP-223 retro guard copies | the atlas, marshal and steward copies | those three CFE retro-guard copies are gone | meta-test |
| STEWRD-CAP-223 retro guard mason | mason Story 54.1 | mason's three CFE retro-guard copies stay | read-through |
| STEWRD-CAP-223 live reruns | the 19 named `tests/scripts` files | each live-tree pass is gone | meta-test |
| STEWRD-CAP-223 mason CFE live tests | mason Story 54.1 | the mason CFE live-tree passes stay with 54.1 | read-through |
| STEWRD-CAP-223 fixture tests | the detector fixture tests | they still run | meta-test |
| STEWRD-CAP-223 caller | a leftover caller of a removed gate | the check fails and names it | unit test |
| STEWRD-CAP-223 flag states | `pyforge.steward.narrowed_gates` in each of its states | each state behaves as declared | `src/shared/packages/pyforge-steward/tests/unit/test_narrowed_gates_flag.py` |

Verify:

- STEWRD-CAP-223 requirements check: given detectors-ci and CI, `scripts/platform_ci_test_requirements_check.py` does not run (meta-test).
- STEWRD-CAP-223 citation fold: given a planted bad citation, `scripts/ad_citation_check.py` fails (unit test).
- STEWRD-CAP-223 names fold: given a planted old skill name, `scripts/canonical_names_check.py` fails (unit test).
- STEWRD-CAP-223 names file: given `docs/governance/canonical-names.toml`, the eight BMAD v6 skill names are present (read-through).
- STEWRD-CAP-223 docs lanes: given the preflight lane list, the two docs lanes are absent (meta-test).
- STEWRD-CAP-223 squash: given the roster before the operator patch, the squash denial is still present (read-through).
- STEWRD-CAP-223 freeze test: given the scripts suite, the freeze test file is absent (`tests/scripts/test_story_246_1_duplicate_and_finished_gates.py`).
- STEWRD-CAP-223 spent scripts test: given the scripts suite, the spent-scripts test file is absent (`tests/scripts/test_story_246_1_duplicate_and_finished_gates.py`).
- STEWRD-CAP-223 execution-branch finished cases: given `tests/scripts/test_bmad_v7_execution_branch_page.py`, the finished-move cases are absent (meta-test).
- STEWRD-CAP-223 execution-branch living cases: given `docs/how-to/build-a-story-on-the-bmad-v7-execution-branch.md`, the living how-to cases still run (meta-test).
- STEWRD-CAP-223 import guard copies: given the 22 named station test files, those `src/platform` import-guard copies are gone (meta-test).
- STEWRD-CAP-223 import guard kept: given the steward suite, `src/shared/packages/pyforge-steward/tests/meta/test_object_store_seam_boundaries.py` still runs (meta-test).
- STEWRD-CAP-223 platform contract: given the platform suite, `src/platform/tests/meta/test_no_pyforge_import.py` still runs (meta-test).
- STEWRD-CAP-223 retro guard copies: given the atlas, marshal and steward copies, those three CFE retro-guard copies are gone (meta-test).
- STEWRD-CAP-223 retro guard mason: given mason Story 54.1, mason's three CFE retro-guard copies stay (read-through).
- STEWRD-CAP-223 live reruns: given the 19 named `tests/scripts` files, each live-tree pass is gone (meta-test).
- STEWRD-CAP-223 mason CFE live tests: given mason Story 54.1, the mason CFE live-tree passes stay with 54.1 (read-through).
- STEWRD-CAP-223 fixture tests: given the detector fixture tests, they still run (meta-test).
- STEWRD-CAP-223 caller: given a leftover caller of a removed gate, the check fails and names it (unit test).
- STEWRD-CAP-223 flag states: `src/shared/packages/pyforge-steward/tests/unit/test_narrowed_gates_flag.py` runs `pyforge.steward.narrowed_gates` in each of its states.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-duplicate-gates-go-and-the-rest-narrow/epic-duplicate-gates-go-and-the-rest-narrow.md, Outcome
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/capabilities-pyforge-steward/capabilities-pyforge-steward.md, STEWRD-CAP-223
- dream — docs/dreams/pyforge-steward.md, 2026-12-30

## Notes

- Operator act: the operator lands the session-hook patch that removes the gh-pr-merge-squash denial. Until that patch lands, the denial stays.
- The policy enforcer map and team-memory enforcement lines follow each removal.
- This Story does not wait on Epic 245.
- Decision: 2026-12-30, operator approved the exact gate list. Requirement and verify lines name those paths. `tests/scripts/test_bmad_v7_execution_branch_page.py` also tests the living how-to page, so only its finished-move cases go.

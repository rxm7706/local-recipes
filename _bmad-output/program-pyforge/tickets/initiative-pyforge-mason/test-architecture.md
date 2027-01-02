---
title: "Test Architecture — pyforge-mason"
type: test-architecture
generator: bmad_tea_playwright.py
generator_version: 3.0.0
status: generated
station: mason
source_fingerprint: 69d4923b95133170
story_count: 166
test_file_count: 51
coverage_target_unit: ">=80%"
coverage_target_integration: ">=70%"
---

# Test Architecture — PyForge Mason

This document is **machine-generated** by `bmad_tea_playwright.py` (v3.0.0). Do not hand-edit; re-run the generator after tickets or tests change.

## Executive Summary

- **Station:** `pyforge-mason`
- **Source:** the initiative's ticket tree (`pyforge.core.ticket_tree`), and each ticket's declared surface
- **Stories parsed:** 166
- **Epics parsed:** 56
- **Test files inventoried:** 51 under `src/shared/packages/pyforge-mason/tests/`
- **Frameworks:** pytest (unit/integration/meta) + Playwright where present
- **Coverage targets:** unit ≥80%, integration ≥70% (gated by Story 19.3)
- **Source fingerprint:** `69d4923b95133170`

## Risk Assessment

### High-risk epics

- Epic 2: Author, build, and submit recipes
- Epic 49: The sample's skill findings reach mason's skill (no capability text moves)

### Medium-risk epics

- Epic 1: Install, run, and diagnose Mason
- Epic 3: Ship a library to both ecosystems
- Epic 4: Bind environments into lockfiles
- Epic 5: Prove the seam holds
- Epic 6: The CFE rebuild — pilot slice, parallel-run, and the re-scope gate
- Epic 7: Machine-checked recipe knowledge
- Epic 8: One pixi base-layer discipline across the Containerfiles
- Epic 9: External integration seams
- Epic 10: Build-engine hook spec
- Epic 11: Mason persona and one portal job (CFE stays)
- Epic 12: The CFE rebuild continues — gate closure and slice 2
- Epic 13: Two feedstock pins admit Python 3.14 (steward 43.5 hybrid decision)
- Epic 14: The eval-quality Windows variant (spec-bmad-suite-lifecycle CAP-7 relay)
- Epic 15: Close the CFE rebuild campaign at slices 1–2
- Epic 16: Turn on what is built — mason's realization-gate and coverage residue
- Epic 17: The recipes/ fleet is stewarded (spec-fleet-stewardship fs:CAP-1..3)
- Epic 18: The recipe CI picks changed recipes from the remote-tracking ref (spec-pyforge-mason MASON-CAP-28)
- Epic 19: Mason has its own skills, and conda-forge-expert is one of them (spec-pyforge-mason MASON-CAP-29)
- Epic 20: No station or environment caps pixi (spec-pyforge-mason MASON-CAP-30)
- Epic 21: Mason packages the intake toolchain (spec-pyforge-mason MASON-CAP-31)
- Epic 22: Twelve recipes lose conda-recipe-manager's leaked sentinel key, and CFE's validation refuses the next one (spec-pyforge-mason MASON-CAP-32)
- Epic 23: CFE's generator asks instead of guessing, a mismatched copyleft licence is refused, and a negative corpus keeps each check honest (spec-pyforge-mason MASON-CAP-33)
- Epic 24: The CFE host-gate tests give the same verdict in any developer shell (spec-pyforge-mason MASON-CAP-34)
- Epic 25: The feedstock refresh campaign is Mason's: every feedstock rxm7706 can modify has a local recipe at its published version (spec-pyforge-mason MASON-CAP-35)
- Epic 26: CFE's tests never ask GitHub whether a recipe maintainer exists (spec-pyforge-mason MASON-CAP-34)
- Epic 27: Phase 4+5 of the deferral burn-down: mason's open medium and low deferrals
- Epic 28: The CFE-rebuild guard reads a SHA field whatever type YAML gives it (spec-pyforge-mason MASON-CAP-16)
- Epic 29: pwndbg's pip check holds: a local pwntools carries the upstream unicorn fix (fix under spec-pyforge-mason MASON-CAP-18 and MASON-CAP-23)
- Epic 30: Recipes that import playwright depend on playwright-python (fix under spec-pyforge-mason MASON-CAP-18 and MASON-CAP-23)
- Epic 31: CFE's fleet-picture ATTENTION test stubs the CI-pause probe (fix under spec-pyforge-mason MASON-CAP-23)
- Epic 32: The mason PRD's FR arrows name the capabilities the Spec carries
- Epic 33: The mason Spec's capability text is whole again, and its NFRs get an owner (spec-one-chain-per-station CHNSTN-CAP-5 amended, CAP-3)
- Epic 34: The atlas's dependency graph and bot health read the conda-forge bot's split repos (fix under spec-pyforge-mason MASON-CAP-24)
- Epic 35: The archived mason Dreams live in one archive home (spec-one-chain-per-station:CHNSTN-CAP-11)
- Epic 36: The absorbed mason Spec folders live in one archive home (spec-one-chain-per-station:CHNSTN-CAP-11)
- Epic 38: Mason's oracle travels: a written public contract and a suite split by what it reads (spec-pyforge-mason MASON-CAP-5, MASON-CAP-7; relay of spec-pyforge-steward:STEWRD-CAP-175)
- Epic 39: Mason's cutover seam: the native factory-island build is a capability, and conda-forge-expert waits for its own Spec (spec-pyforge-mason MASON-CAP-36)
- Epic 40: The conda-forge-expert scripts read the pixi configuration pixi reads (spec-pyforge-mason MASON-CAP-1)
- Epic 41: The pypi-test rehearsal asks the index it uploads to (spec-pyforge-mason MASON-CAP-3, MASON-CAP-5)
- Epic 42: A failed wrapped tool makes mason exit 1 (spec-pyforge-mason MASON-CAP-2, MASON-CAP-5)
- Epic 43: Mason's exit codes are held to their declared domain (spec-pyforge-steward:STEWRD-CAP-184; spec-pyforge-mason MASON-CAP-5)
- Epic 44: Mason's verbs take both spellings for JSON (spec-pyforge-steward:STEWRD-CAP-185)
- Epic 45: Mason's build-engine plugins are registered under mason's name (spec-pyforge-unifying-strategy:UNIFY-CAP-18)
- Epic 47: Mason's types are checked whole (spec-pyforge-mason MASON-CAP-5)
- Epic 48: The recipe audits read each recipe once, and the meta suite runs under xdist (spec-pyforge-steward:STEWRD-CAP-175)
- Epic 50: The deferral burn-down closes what is done and fixes what is small
- Epic 51: The full CFE net runs under xdist, and a skip it does not expect fails it (spec-pyforge-steward:STEWRD-CAP-175)
- Epic 52: Mason's converted history passes v7's rules (spec-pyforge-steward:STEWRD-CAP-200)
- Epic 53: The conda-forge-expert skill loads a short body (MASON-CAP-38)
- Epic 54: Mason drops its finished CFE history checks (MASON-CAP-39)
- Epic 55: The conda-forge.yml guidance and the BMAD recipes match conda-forge (MASON-CAP-18, MASON-CAP-26)

### Low-risk epics

- Epic 37: The mason Spec, PRD and package say what is built (spec-pyforge-mason MASON-CAP-2, spec-pyforge-mason:MASON-CAP-8..MASON-CAP-35, MASON-CAP-37)
- Epic 46: Mason's self-diagnosis is not called doctor (spec-pyforge-mason MASON-CAP-5, MASON-CAP-29)
- Epic 56: The BMAD packages are tested as a user installs them (MASON-CAP-18)

## Test Inventory

| Relative path | Level | Linked stories |
|---------------|-------|----------------|
| `src/shared/packages/pyforge-mason/tests/integration/test_delegation_fidelity.py` | integration | none observed |
| `src/shared/packages/pyforge-mason/tests/integration/test_package_build.py` | integration | none observed |
| `src/shared/packages/pyforge-mason/tests/integration/test_package_ship.py` | integration | none observed |
| `src/shared/packages/pyforge-mason/tests/meta/test_adapter_sole_caller.py` | meta | 38.2 |
| `src/shared/packages/pyforge-mason/tests/meta/test_capability_tiers.py` | meta | 38.2 |
| `src/shared/packages/pyforge-mason/tests/meta/test_cfe_adapter_argv_live.py` | meta | 38.3 |
| `src/shared/packages/pyforge-mason/tests/meta/test_cfe_import_floor_env_sync.py` | meta | 38.2 |
| `src/shared/packages/pyforge-mason/tests/meta/test_cfe_independence.py` | meta | 38.2 |
| `src/shared/packages/pyforge-mason/tests/meta/test_credential_isolation.py` | meta | 38.2 |
| `src/shared/packages/pyforge-mason/tests/meta/test_dependency_direction.py` | meta | 38.2 |
| `src/shared/packages/pyforge-mason/tests/meta/test_engine_version_range_sync.py` | meta | 38.2 |
| `src/shared/packages/pyforge-mason/tests/meta/test_exit_code_ownership.py` | meta | 38.2 |
| `src/shared/packages/pyforge-mason/tests/meta/test_exit_codes_match_the_exit_declaration.py` | meta | 43.1 |
| `src/shared/packages/pyforge-mason/tests/meta/test_finished_cfe_history_checks_go.py` | meta | none observed |
| `src/shared/packages/pyforge-mason/tests/meta/test_live_tree_split.py` | meta | 38.2 |
| `src/shared/packages/pyforge-mason/tests/meta/test_mason_skills.py` | meta | 38.2 |
| `src/shared/packages/pyforge-mason/tests/meta/test_namespace_is_implicit.py` | meta | 38.2 |
| `src/shared/packages/pyforge-mason/tests/meta/test_no_config_file.py` | meta | 38.2 |
| `src/shared/packages/pyforge-mason/tests/meta/test_no_recipe_knowledge.py` | meta | 38.2, 53.1 |
| `src/shared/packages/pyforge-mason/tests/meta/test_persona_consults_cfe.py` | meta | 38.2, 46.2 |
| `src/shared/packages/pyforge-mason/tests/meta/test_portal_last_diagnose.py` | meta | 38.2 |
| `src/shared/packages/pyforge-mason/tests/meta/test_public_contract.py` | meta | 38.1 |
| `src/shared/packages/pyforge-mason/tests/meta/test_recipe_floor_matches_scripts.py` | meta | none observed |
| `src/shared/packages/pyforge-mason/tests/meta/test_render_ownership.py` | meta | 38.2 |
| `src/shared/packages/pyforge-mason/tests/meta/test_skf_mason_skill.py` | meta | 38.2, 46.3 |
| `src/shared/packages/pyforge-mason/tests/unit/test_airgap_contract.py` | unit | 38.2 |
| `src/shared/packages/pyforge-mason/tests/unit/test_boot_reconcile.py` | unit | 38.2 |
| `src/shared/packages/pyforge-mason/tests/unit/test_build_hooks.py` | unit | 38.2, 45.1 |
| `src/shared/packages/pyforge-mason/tests/unit/test_cfe.py` | unit | 38.2, 47.1 |
| `src/shared/packages/pyforge-mason/tests/unit/test_cfe_rebuild_guard_merges.py` | unit | 38.2 |
| `src/shared/packages/pyforge-mason/tests/unit/test_cfe_seam_flag.py` | unit | none observed |
| `src/shared/packages/pyforge-mason/tests/unit/test_cli.py` | unit | 38.2, 41.1, 46.1, 46.2 |
| `src/shared/packages/pyforge-mason/tests/unit/test_doctor.py` | unit | 38.2 |
| `src/shared/packages/pyforge-mason/tests/unit/test_engines.py` | unit | 38.2 |
| `src/shared/packages/pyforge-mason/tests/unit/test_engines_condalock.py` | unit | 38.2 |
| `src/shared/packages/pyforge-mason/tests/unit/test_engines_gh.py` | unit | 38.2 |
| `src/shared/packages/pyforge-mason/tests/unit/test_engines_pep517.py` | unit | 38.2 |
| `src/shared/packages/pyforge-mason/tests/unit/test_engines_pixi.py` | unit | 38.2 |
| `src/shared/packages/pyforge-mason/tests/unit/test_engines_twine.py` | unit | 38.2 |
| `src/shared/packages/pyforge-mason/tests/unit/test_environment.py` | unit | 38.2 |
| `src/shared/packages/pyforge-mason/tests/unit/test_errors.py` | unit | 38.2 |
| `src/shared/packages/pyforge-mason/tests/unit/test_exit_codes.py` | unit | 38.2 |
| `src/shared/packages/pyforge-mason/tests/unit/test_factory_island.py` | unit | 39.1 |
| `src/shared/packages/pyforge-mason/tests/unit/test_fake_cfe_root_fixture.py` | unit | 38.2 |
| `src/shared/packages/pyforge-mason/tests/unit/test_models.py` | unit | 38.2 |
| `src/shared/packages/pyforge-mason/tests/unit/test_package.py` | unit | 38.2, 41.1, 47.1 |
| `src/shared/packages/pyforge-mason/tests/unit/test_pypi_index.py` | unit | 38.2, 41.1 |
| `src/shared/packages/pyforge-mason/tests/unit/test_recipe.py` | unit | 38.2, 47.1 |
| `src/shared/packages/pyforge-mason/tests/unit/test_recipe_update_help.py` | unit | 37.3 |
| `src/shared/packages/pyforge-mason/tests/unit/test_render.py` | unit | 38.2 |
| `src/shared/packages/pyforge-mason/tests/unit/test_resolve.py` | unit | 38.2 |

## Story Coverage Matrix

| Story | Title | Linked test files |
|-------|-------|-------------------|
| 1.1 | Workspace member scaffold and dual-artifact build | none observed |
| 1.2 | CLI noun-verb structure and global flags | none observed |
| 1.3 | Error taxonomy and exit-code contract | none observed |
| 1.4 | Dual output format with stream discipline | none observed |
| 1.5 | CFE root resolution chain | none observed |
| 1.6 | Interpreter selection and CFE import-floor probe | none observed |
| 1.7 | Degradation when CFE is unavailable | none observed |
| 1.8 | `mason doctor` | none observed |
| 1.9 | Fake CFE root fixture and test harness | none observed |
| 1.10 | Configuration surface, logging, and child-output streaming | none observed |
| 2.1 | The CFE port | none observed |
| 2.2 | The seam guard | none observed |
| 2.3 | Credential isolation | none observed |
| 2.4 | `mason recipe new` | none observed |
| 2.5 | `mason recipe validate` | none observed |
| 2.6 | `mason recipe build` | none observed |
| 2.7 | `mason recipe diagnose` | none observed |
| 2.8 | `mason recipe optimize` and `mason recipe scan` | none observed |
| 2.9 | `mason recipe submit` | none observed |
| 2.10 | `mason recipe update` | none observed |
| 3.1 | Engine protocol and provisioning | none observed |
| 3.2 | `mason package build` | none observed |
| 3.3 | Ship-target vocabulary and dry-run default | none observed |
| 3.4 | The `pypi` ship target | none observed |
| 3.5 | The `channel:<name>` ship target | none observed |
| 3.6 | The `conda-forge` ship target | none observed |
| 3.7 | Asymmetric receipts, partial failure, and idempotence | none observed |
| 3.8 | Mason ships Mason | none observed |
| 3.9 | The `ship` verb and TestPyPI rehearsal | none observed |
| 4.1 | Lock engine adapter and provenance | none observed |
| 4.2 | Manifest discovery | none observed |
| 4.3 | `mason environment lock` | none observed |
| 4.4 | `mason environment check` | none observed |
| 4.5 | A repeated --platform keeps every value | none observed |
| 5.1 | CFE-independence test | none observed |
| 5.2 | Governance test | none observed |
| 5.3 | Delegation-fidelity test | none observed |
| 5.4 | Free-inheritance verification | none observed |
| 5.5 | Rule-2 conda-forge-expert retrospective | none observed |
| 6.1 | Slice map and campaign state | none observed |
| 6.2 | The divergence-and-endgame guard, proven red first | none observed |
| 6.3 | Pilot slice — recipe generation, built and parallel-validated | none observed |
| 6.4 | The re-scope gate — measured cost, recorded decision | none observed |
| 7.1 | The failure catalog derives from the skill spec | none observed |
| 7.2 | The pointers lint and the drift gates | none observed |
| 8.1 | The convention is written and guarded | none observed |
| 9.1 | The repo's CI is consumable via workflow_call | none observed |
| 9.2 | The air-gap distribution contract has a socket | none observed |
| 10.1 | Extract the build-engine hook | none observed |
| 11.1 | BMAD persona consults conda-forge-expert | none observed |
| 11.2 | First portal slice — last diagnose | none observed |
| 12.1 | Landed retros are mirrored into the pilot brief | none observed |
| 12.2 | CI enforcement for the guard and the equivalence net | none observed |
| 12.3 | The real audit tool backs the pilot zero-drift claim | none observed |
| 12.4 | The re-scope gate is machine-enforced | none observed |
| 12.5 | The ownership decision is recorded | none observed |
| 12.6 | Slice 2 brief — cross-slice dependencies re-derived first | none observed |
| 12.7 | Slice 2 compiled and equivalence-validated | none observed |
| 12.8 | The slice-2 re-scope checkpoint | none observed |
| 13.1 | langflow-base onnxruntime pin admits Python 3.14 | none observed |
| 13.2 | dbgpt-client sqlalchemy cap admits Python 3.14 | none observed |
| 14.1 | `bmad-eval-quality` builds a `__win` variant | none observed |
| 15.1 | Close the CFE rebuild campaign — cut callers over to slices 1–2 or retire the... | none observed |
| 15.2 | Rule-2 retro for Story 13.2 lands in the CFE skill | none observed |
| 16.1 | Mason's own env satisfies the CFE import floor | none observed |
| 16.2 | A first estate caller of `mason recipe` | none observed |
| 16.3 | Mason's MCP tool surface passes the CLI⇄tool parity gate | none observed |
| 16.4 | The Containerfile convention guard derives its file list | none observed |
| 17.1 | The local mirror is the source of truth | none observed |
| 17.2 | Every local recipe carries its internal metadata, stripped on push | none observed |
| 17.3 | The recurring campaigns have a home and a record | none observed |
| 18.1 | The recipe CI picks changed recipes from the remote-tracking ref | none observed |
| 19.1 | Mason's station skill is SKF-compiled, exported and consulted by the persona | none observed |
| 19.2 | The package craft skill teaches mason package build and ship | none observed |
| 19.3 | The environment craft skill teaches mason environment lock and check | none observed |
| 19.4 | The two feedstock campaigns become Mason skills | none observed |
| 19.5 | The closing Rule-2 retro teaches conda-forge-expert it is one of Mason's skills | none observed |
| 19.6 | Mason's skill meta-tests scan every skill file, G-id and CLI verb | none observed |
| 20.1 | Mason's pixi run-dependency is a floor, and a guard reds any pixi ceiling | none observed |
| 21.1 | git-pkgs builds green from source as a local recipe | none observed |
| 21.2 | forge builds green from source as a local recipe | none observed |
| 21.3 | gitgres builds green against PostgreSQL 17 from a pinned commit | none observed |
| 21.4 | opengrep is repackaged from its release binaries as a local-only recipe | none observed |
| 21.5 | pptxgenjs-plus-jsx builds green beside its pptxgenjs-plus sibling | none observed |
| 22.1 | The twelve recipes carrying conda-recipe-manager's sentinel key are repaired | none observed |
| 22.2 | CFE's validation reds a recipe with a non-string key or a Python object repr | none observed |
| 22.3 | ctng-compilers loses its sentinel key once rattler-build renders its output g... | none observed |
| 22.4 | vc loses its sentinel key once rattler-build can emit its vc14 track feature | none observed |
| 23.1 | CFE refuses a copyleft -only licence whose LICENSE grants any later version | none observed |
| 23.2 | CFE's recipe generator asks instead of guessing | none observed |
| 23.3 | A negative corpus proves each CFE check keeps rejecting its defect | none observed |
| 24.1 | CFE's host-gate tests pass in any developer shell | none observed |
| 25.1 | Track A's Wave H refreshes the sole-maintainer recipes the first waves missed | none observed |
| 25.2 | Track B refreshes the co-maintained recipes and keeps every other maintainer'... | none observed |
| 25.3 | CFE gains a tracked bulk recipe-refresh driver that the refresh waves run thr... | none observed |
| 25.4 | Wave 0's leftover recipes end repaired or carry a recorded reason | none observed |
| 25.5 | Track B batch 1 refreshes airflow-code-editor through django-countries | none observed |
| 25.6 | Track B batch 2 refreshes django-fsm-log through import-linter | none observed |
| 25.7 | Track B batch 3 refreshes jhub-apps through niquests | none observed |
| 25.8 | Track B batch 4 refreshes ocrmypdf through pysqlite3 | none observed |
| 25.9 | Track B batch 5 refreshes redshift_connector through zxing-cpp | none observed |
| 25.10 | Track B batch 6 refreshes OpenTelemetry's core packages and exporters | none observed |
| 25.11 | Track B batch 7 refreshes OpenTelemetry instrumentation from distro through h... | none observed |
| 25.12 | Track B batch 8 refreshes OpenTelemetry instrumentation from mysql through wsgi | none observed |
| 25.13 | Wave F mirrors the two co-maintained feedstocks that have no local recipe | none observed |
| 25.14 | Wave F's other 18 packages are built by their feedstock's own mirror | none observed |
| 25.15 | Six duplicate recipe directories retire into recipes/langflow and recipes/dbt | none observed |
| 25.16 | Three dbt adapter recipes are re-mirrored from their own feedstocks | none observed |
| 25.17 | Epic 25's recipes carry the build records their stories claim | none observed |
| 25.18 | Wave A's no-refresh recipes are re-bucketed live from the atlas | none observed |
| 25.19 | The recipes that still record a failed build get their own build | none observed |
| 25.20 | refresh-wave records what a build did | none observed |
| 25.21 | refresh-wave keeps build logs, render-checks first and renders URL expressions | none observed |
| 25.22 | The in-scope recipes take back what the identity mirror dropped | none observed |
| 25.23 | reactpy-django retires | none observed |
| 26.1 | CFE's tests never ask GitHub whether a recipe maintainer exists | none observed |
| 26.2 | CFE's tests never fetch conda-smithy's remote lint data | none observed |
| 27.1 | Mason's package and the repo tooling it owns close their open deferrals | none observed |
| 27.2 | CFE, its failure catalog and the closed rebuild campaign's records close thei... | none observed |
| 28.1 | The rebuild guard reads a SHA field whatever type YAML gives it | none observed |
| 29.1 | pwndbg passes pip check with a local pwntools that carries the upstream unico... | none observed |
| 30.1 | Recipes that import playwright depend on playwright-python | none observed |
| 31.1 | The fleet-picture ATTENTION test stubs the CI-pause probe | none observed |
| 32.1 | Every mason PRD FR arrow names the Spec capability that realizes it | none observed |
| 33.1 | The mason Spec's fold-cut capability text is restored | none observed |
| 33.2 | 33.2: Every mason NFR names the capabilities it bounds | none observed |
| 34.1 | The atlas reads the conda-forge bot's split graph repos | none observed |
| 35.1 | Mason's twelve archived Dreams leave the live tree | none observed |
| 36.1 | Mason's absorbed Spec folders move to the archive home | none observed |
| 37.1 | The mason Spec defines each capability once and marks it as it stands | none observed |
| 37.2 | The mason brief, PRD and spine are reviewed against the Spec they derive from | none observed |
| 37.3 | Mason's package states what it does: update's help, the Python floor and the ... | `src/shared/packages/pyforge-mason/tests/unit/test_recipe_update_help.py` |
| 37.4 | Mason's change closes: retro, surface reconcile, deferrals and ledger | none observed |
| 38.1 | Mason's public contract is written down, and a meta-test holds the code to it | `src/shared/packages/pyforge-mason/tests/meta/test_public_contract.py` |
| 38.2 | Mason's suite runs as a package half and a live-tree half | `src/shared/packages/pyforge-mason/tests/meta/test_adapter_sole_caller.py`, `src/shared/packages/pyforge-mason/tests/meta/test_capability_tiers.py`, `src/shared/packages/pyforge-mason/tests/meta/test_cfe_import_floor_env_sync.py`, `src/shared/packages/pyforge-mason/tests/meta/test_cfe_independence.py`, `src/shared/packages/pyforge-mason/tests/meta/test_credential_isolation.py`, `src/shared/packages/pyforge-mason/tests/meta/test_dependency_direction.py`, `src/shared/packages/pyforge-mason/tests/meta/test_engine_version_range_sync.py`, `src/shared/packages/pyforge-mason/tests/meta/test_exit_code_ownership.py`, `src/shared/packages/pyforge-mason/tests/meta/test_live_tree_split.py`, `src/shared/packages/pyforge-mason/tests/meta/test_mason_skills.py`, `src/shared/packages/pyforge-mason/tests/meta/test_namespace_is_implicit.py`, `src/shared/packages/pyforge-mason/tests/meta/test_no_config_file.py`, `src/shared/packages/pyforge-mason/tests/meta/test_no_recipe_knowledge.py`, `src/shared/packages/pyforge-mason/tests/meta/test_persona_consults_cfe.py`, `src/shared/packages/pyforge-mason/tests/meta/test_portal_last_diagnose.py`, `src/shared/packages/pyforge-mason/tests/meta/test_render_ownership.py`, `src/shared/packages/pyforge-mason/tests/meta/test_skf_mason_skill.py`, `src/shared/packages/pyforge-mason/tests/unit/test_airgap_contract.py`, `src/shared/packages/pyforge-mason/tests/unit/test_boot_reconcile.py`, `src/shared/packages/pyforge-mason/tests/unit/test_build_hooks.py`, `src/shared/packages/pyforge-mason/tests/unit/test_cfe.py`, `src/shared/packages/pyforge-mason/tests/unit/test_cfe_rebuild_guard_merges.py`, `src/shared/packages/pyforge-mason/tests/unit/test_cli.py`, `src/shared/packages/pyforge-mason/tests/unit/test_doctor.py`, `src/shared/packages/pyforge-mason/tests/unit/test_engines.py`, `src/shared/packages/pyforge-mason/tests/unit/test_engines_condalock.py`, `src/shared/packages/pyforge-mason/tests/unit/test_engines_gh.py`, `src/shared/packages/pyforge-mason/tests/unit/test_engines_pep517.py`, `src/shared/packages/pyforge-mason/tests/unit/test_engines_pixi.py`, `src/shared/packages/pyforge-mason/tests/unit/test_engines_twine.py`, `src/shared/packages/pyforge-mason/tests/unit/test_environment.py`, `src/shared/packages/pyforge-mason/tests/unit/test_errors.py`, `src/shared/packages/pyforge-mason/tests/unit/test_exit_codes.py`, `src/shared/packages/pyforge-mason/tests/unit/test_fake_cfe_root_fixture.py`, `src/shared/packages/pyforge-mason/tests/unit/test_models.py`, `src/shared/packages/pyforge-mason/tests/unit/test_package.py`, `src/shared/packages/pyforge-mason/tests/unit/test_pypi_index.py`, `src/shared/packages/pyforge-mason/tests/unit/test_recipe.py`, `src/shared/packages/pyforge-mason/tests/unit/test_render.py`, `src/shared/packages/pyforge-mason/tests/unit/test_resolve.py` |
| 38.3 | Mason's adapters pass only what the wrapped scripts declare | `src/shared/packages/pyforge-mason/tests/meta/test_cfe_adapter_argv_live.py` |
| 39.1 | The factory-island build is a mason capability, and its error names only what... | `src/shared/packages/pyforge-mason/tests/unit/test_factory_island.py` |
| 39.2 | conda-forge-expert gets its own Spec after the root of record flips | none observed |
| 40.1 | The CFE scripts merge the pixi config layers, and the MCP reference names the... | none observed |
| 41.1 | The pypi-test rehearsal asks the index it uploads to, and a wrapped tool's fa... | `src/shared/packages/pyforge-mason/tests/unit/test_cli.py`, `src/shared/packages/pyforge-mason/tests/unit/test_package.py`, `src/shared/packages/pyforge-mason/tests/unit/test_pypi_index.py` |
| 42.1 | A failed wrapped tool makes mason exit 1 | none observed |
| 43.1 | Mason's exit codes are held to their declared domain | `src/shared/packages/pyforge-mason/tests/meta/test_exit_codes_match_the_exit_declaration.py` |
| 44.1 | Mason's verbs take both spellings for JSON | none observed |
| 45.1 | Mason's build-engine plugins are registered under mason's name | `src/shared/packages/pyforge-mason/tests/unit/test_build_hooks.py` |
| 46.1 | Mason's self-diagnosis is mason self-check, and mason doctor is its old name | `src/shared/packages/pyforge-mason/tests/unit/test_cli.py` |
| 46.2 | Mason's doctor is gone, and self-check is the one name | `src/shared/packages/pyforge-mason/tests/meta/test_persona_consults_cfe.py`, `src/shared/packages/pyforge-mason/tests/unit/test_cli.py` |
| 46.3 | The mason station skill documents mason self-check | `src/shared/packages/pyforge-mason/tests/meta/test_skf_mason_skill.py` |
| 47.1 | Mason's types are checked whole | `src/shared/packages/pyforge-mason/tests/unit/test_cfe.py`, `src/shared/packages/pyforge-mason/tests/unit/test_package.py`, `src/shared/packages/pyforge-mason/tests/unit/test_recipe.py` |
| 48.1 | The recipe audits read each recipe once, and the meta suite runs under xdist | none observed |
| 49.1 | Mason's skill shows the environment and the credentials its commands need, an... | none observed |
| 50.1 | the ledger closes the rows the burn-down found done | none observed |
| 50.2 | the burn-down's quick fixes | none observed |
| 51.1 | The full CFE net runs under xdist, and a skip it does not expect fails it | none observed |
| 52.1 | mason's requirement lines pass spec lint, each changed through bmad-agent-po | none observed |
| 52.2 | mason's plans and entries pass the ticket trace | none observed |
| 53.1 | the skill's body is short, and no rule is lost | `src/shared/packages/pyforge-mason/tests/meta/test_no_recipe_knowledge.py` |
| 54.1 | finished CFE history checks go | none observed |
| 55.1 | the full conda-forge.yml reference names no key of the bot block | none observed |
| 55.2 | a generated conda-forge.yml cross-builds ARM where conda-forge has runners | none observed |
| 55.3 | the BMAD recipes match conda-forge | none observed |
| 56.1 | the documented install commands work on three platforms | none observed |
| 56.2 | recipes for the studio modules and sample data | none observed |
| 56.3 | the BMAD workflow publishes to a channel | none observed |
| 56.4 | one page sets up, installs and tests BMAD from the packages | none observed |
| 56.5 | a new and an existing repository know what to configure for BMAD | none observed |
| 56.6 | the Windows workflow builds and publishes a recipe again | none observed |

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
python scripts/bmad_tea_playwright.py --project pyforge-mason
python scripts/bmad_tea_playwright.py --all
python scripts/bmad_tea_playwright.py --project pyforge-mason --check
python scripts/bmad_tea_playwright.py --all --check
```

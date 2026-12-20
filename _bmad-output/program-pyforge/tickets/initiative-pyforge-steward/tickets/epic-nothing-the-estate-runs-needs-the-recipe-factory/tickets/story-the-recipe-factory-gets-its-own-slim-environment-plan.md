---
title: '159.2: the recipe factory gets its own slim environment, cfe, and the pinning is read from the running prefix'
type: chore
ticket: 2
created: '2026-12-03'
status: done
story: 159-2-the-recipe-factory-gets-its-own-slim-environment-cfe-and-the-pinning-is-read-from-the-running-prefix
spec: spec-pyforge-steward
difficulty: 'hard'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
surface:
  - 'pixi.toml'
  - 'pixi.lock'
  - 'environment.yaml'
  - '.claude/scripts/conda-forge-expert/native-build.sh'
  - '.claude/scripts/conda-forge-expert/cross-build.sh'
  - '.claude/skills/conda-forge-expert/scripts/_paths.py'
  - '.claude/skills/conda-forge-expert/scripts/recipe-generator.py'
  - '.claude/skills/conda-forge-expert/scripts/recipe_optimizer.py'
  - '.claude/skills/conda-forge-expert/scripts/refresh_wave.py'
  - '.claude/tools/conda_forge_server.py'
  - '.claude/skills/conda-forge-expert/tests/meta/test_no_redundant_python_min.py'
  - '.claude/skills/conda-forge-expert/tests/unit/test_recipe_optimizer.py'
  - '.claude/skills/conda-forge-expert/tests/unit/test_recipe_optimizer_python_floor.py'
  - '.claude/skills/conda-forge-expert/tests/meta/test_refresh_wave_wiring.py'
  - 'src/shared/packages/pyforge-steward/tests/meta/test_pixi_task_names_one_per_environment.py'
  - 'docs/foundry/sbom-gaps.md'
  - '_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-159-2-the-recipe-factory-gets-its-own-slim-environment-cfe-and-the-pinning-is-read-from-the-running-prefix.md'
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md
  - docs/dreams/pyforge-steward.md
  - .claude/skills/conda-forge-expert/SKILL.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** The factory's CFE, test and build tasks lived in `[feature.local-recipes.tasks]`, so every recipe task, the CFE regression net and the recipe MCP server ran in a 9.3 GB environment of 1,157 packages that carries `dagster`, `transformers`, `llama.cpp` and `wagtail`, none of which the factory imports. Six files read `.pixi/envs/local-recipes/conda_build_config.yaml` by that path, so a recipe build in any other environment ran without the conda-forge pinning overlay; `pyforge-mason` and `pyforge-guild` carried no pinning package; only `feature.local-recipes` sourced `.env`.

**Approach:** `cfe` is composed by feature name: `interpreter`, `node`, `python`, `spec-kit`, `pyforge-marshal`, `pyforge-doctor`, `pyforge-mason` (whose `rattler-build` and `conda-forge-metadata` pins it reuses, never copies), `openfeature-file-eval`, `build`, `grayskull`, `host-tools`, and two features of its own: `cfe` (only what the composed features lack, `pyarrow`, and the `.env` loader `scripts/load-env.sh` as its activation script) and `cfe-tasks` (the 79 factory tasks, moved by header rename, `lint` among them from Story 159.3). Each of the six readers takes the pinning from `$CONDA_PREFIX` (else `sys.prefix`) through `_paths.get_pinning_config()` or the same expression; `conda-forge-pinning` joins the `pyforge-mason` and `pyforge-guild` features (ruling 13); `pyforge-foundry-full` and `pyforge-foundry-full-stack` compose the two new features. A steward meta-test fails when a task name is defined in two features composed into one environment. The window refusal of the original AC is not built: Epic 159's amendment (ruling 17) lands all six Stories at once, so no environment on `main` composes a task another one provides.

Ledger key: `159-2-the-recipe-factory-gets-its-own-slim-environment-cfe-and-the-pinning-is-read-from-the-running-prefix`. Type / Effort / Deps: chore / L / 159.1. Flag: none (`type: chore`).

### Living CAP citations

- spec-pyforge-steward STEWRD-CAP-188 (the environment and its tasks) and STEWRD-CAP-190 (the pinning); works with STEWRD-CAP-5, STEWRD-CAP-151 and STEWRD-CAP-175 and with `spec-pyforge-mason`; no AD moves.

## Boundaries & Constraints

**Always:**
- Compose by feature name; a dependency list is never copied.
- `pixi.toml`, `pixi.lock` and `environment.yaml` move in one change; the lock moves by `pixi lock` alone.
- The CFE edits land as a `retro(cfe):` commit that moves the skill's `CHANGELOG.md`.

**Never:**
- Never carry `conda-smithy`, `google-cloud-bigquery`, `appthreat-vulnerability-db`, `dagster`, `transformers`, `llama.cpp` or `wagtail` in `cfe`.
- Never lower a pin or add a hold to make the solve pass.
- Never hand-edit `SPEC.md` or `sprint-status-ledger.yaml`.

## Acceptance Criteria

**Given** the factory's tasks sit in `local-recipes`, six files read the pinning by that environment's path, and neither `pyforge-mason` nor `pyforge-guild` carries a pinning package
**When** `cfe` is composed as above, the six readers take the file from the running prefix, the tasks move by header rename with each name in one feature, and the pinning package joins the two features
**Then** `pixi install -e cfe` lands under 2.5 GiB on disk (ruling 15); `pixi run -e cfe test-ci` runs; `conda_build_config.yaml` exists at the `cfe`, `pyforge-mason` and `pyforge-guild` prefixes; `test_pixi_task_names_one_per_environment.py` fails on a planted manifest that defines one task in two composed features; `sbom-gaps-check` is green with the `pin:pyarrow` row gone
**And** `cfe` carries none of the named heavies; `local-recipes` composes no task feature (Epic 159 amendment)
</intent-contract>

## Binding

- Capabilities: spec-pyforge-steward STEWRD-CAP-188 and STEWRD-CAP-190; no AD moves.
- Dream: `docs/dreams/pyforge-steward.md`, the 2026-12-03 entry, rulings 2, 3, 11, 13, 15 and 17.
- Epic: Epic 159 and its 2026-12-03 amendment.
- Ledger key: `159-2-the-recipe-factory-gets-its-own-slim-environment-cfe-and-the-pinning-is-read-from-the-running-prefix`.
- Landing: one PR for Stories 159.1 to 159.6 (ruling 17); an independent review in a fresh session before merge.

## Verification

**Commands:**
- `du -sb .pixi/envs/cfe` -- expected: below 2,684,354,560 bytes (2.5 GiB).
- `pixi run --frozen -e cfe test-ci` -- expected: exit 0.
- `pixi run --frozen -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/meta/test_pixi_task_names_one_per_environment.py -q` -- expected: exit 0.
- `pixi run --frozen -e pyforge-guild sbom-gaps-check` -- expected: exit 0.

## Spec Change Log

- 2026-12-03: minted from Epic 159 and its amendment. `cfe` measured 1,984,670,501 bytes on disk (1.85 GiB); `conda_build_config.yaml` is present at the `cfe` and `pyforge-guild` prefixes; `pixi lock` exits 0 with no warning.
- 2026-12-03, the independent review: it read `cfe` at about 2,041 MiB with `du -sm` (allocated blocks); `du -sb` reads 2,000,693,090 bytes (1.86 GiB) after the suites ran in it. Both are under the 2.5 GiB bound.
- 2026-12-03: status done after the independent review's fixes; the full-scope pr-preflight on the committed tree is the merge bar.

## Criteria from v6 epics.md (Story 159.2)

As a maintainer who builds and lints conda-forge recipes,
I want one slim environment, composed by feature name, that carries the factory and its regression net,
So that a recipe task, the full CFE net and the recipe MCP server run without the 9.3 GB environment, a build finds the conda-forge pinning in the environment it runs in, and the old environment refuses what has moved.

**Type:** chore • **Effort:** L • **Deps:** 159.1 • **FR/AD:** spec-pyforge-steward STEWRD-CAP-188 (the environment and its tasks), spec-pyforge-steward STEWRD-CAP-190 (the pinning) and spec-pyforge-steward STEWRD-CAP-187 (the window's refusal); FR-61, FR-62, FR-64; works with spec-pyforge-steward STEWRD-CAP-5, STEWRD-CAP-151 and STEWRD-CAP-175, and with `spec-pyforge-mason`; no AD moves
**Flag:** none (`type: chore`; the flag rule binds `type: feature` only)
**Surface:** `pixi.toml` (the `cfe` and `cfe-tasks` features, the `cfe` environment, the factory's tasks moved by header rename, `conda-forge-pinning` in the `pyforge-mason` and `pyforge-guild` features, `cfe` composed into `pyforge-foundry-full`), `pixi.lock`, `environment.yaml`, `.claude/scripts/conda-forge-expert/native-build.sh`, `.claude/scripts/conda-forge-expert/cross-build.sh`, `.claude/skills/conda-forge-expert/scripts/recipe-generator.py`, `.claude/skills/conda-forge-expert/scripts/recipe_optimizer.py`, `.claude/skills/conda-forge-expert/scripts/refresh_wave.py`, `.claude/tools/conda_forge_server.py`, `scripts/load-env.sh`, `.claude/hooks/pre-shell.py`, `docs/governance/guild-roster.json`, `tests/scripts/test_pre_shell_hook.py`, `.claude/skills/conda-forge-expert/tests/meta/test_no_redundant_python_min.py`, `.claude/skills/conda-forge-expert/tests/unit/test_recipe_optimizer.py`, `.claude/skills/conda-forge-expert/tests/unit/test_recipe_optimizer_python_floor.py`, `.claude/skills/conda-forge-expert/tests/meta/test_refresh_wave_wiring.py`, `docs/foundry/sbom-gaps.md` (the derived rows follow the move: `pin:pyarrow` leaves)
**Given** the factory's 77 CFE, test and build tasks sit in `[feature.local-recipes.tasks]`; six files read `.pixi/envs/local-recipes/conda_build_config.yaml` (`native-build.sh`, `cross-build.sh`, `recipe-generator.py`, `recipe_optimizer.py`, `refresh_wave.py` and `conda_forge_server.py`, which reads it twice), the two shell scripts warning and the Python sites falling back to a literal default when it is absent; `pyforge-mason` and `pyforge-guild` carry no pinning package; only `feature.local-recipes` sources `.env`; three task names (`atlas-phase`, `build-cf-atlas`, `detail-cf-atlas`) are defined by both `local-recipes` and `vuln-db`; and the only hook rule that refuses a task run through `local-recipes` covers the `guild-tasks` set (`match_guild_task_via_local_recipes`)
**When** `cfe` is composed from the marshal and doctor features, `build`, `grayskull` and two features of its own (a tasks-only feature, and a dependency feature holding only what the composed features lack, today `pyarrow`; `rattler-build` and `conda-forge-metadata` are `pyforge-mason`'s own pins, which `cfe` names by composing that feature or one shared declaration and never copies, the solve re-trialled), the six files read the file from `$CONDA_PREFIX`, the tasks move by header rename with each name in one feature, `pyforge-foundry-full` composes the two new features, and the hook rule is generalised to every task a feature other than `local-recipes` owns, read live from `pixi.toml`; `conda-smithy`, `google-cloud-bigquery`, `appthreat-vulnerability-db`, `dagster`, `transformers`, `llama.cpp` and `wagtail` are not in `cfe`
**Then** `pixi install -e cfe` from cold lands under 2.5 GiB on disk (about 1.9 GB in the trial); `pixi run -e cfe test-ci` runs; with `local-recipes` not installed, `mason recipe build` of a recipe using `${{ python_min }}` renders with the overlay in `pyforge-mason` and in `pyforge-guild`, and `pixi run -e cfe recipe-build` does in `cfe`; `conda_build_config.yaml` exists at each of the three prefixes; a test fails when a task name is defined in two features composed into one environment; `pixi run -e local-recipes <task>` is refused by the hook, with the roster's reason, for a task in `cfe-tasks` and for a moved atlas task (planted cases in `test_pre_shell_hook.py`); `sbom-gaps-check` stays green with the `pin:pyarrow` row gone
**And** the CFE edits land as a `retro(cfe):` commit that moves the skill's `CHANGELOG.md`; `pixi.toml`, `pixi.lock` and `environment.yaml` move in one change; `cfe` joins no solve-group in this Story
**Status:** done

## Covers (v7 ids)

Added 2026-12-19 by steward Story 166.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `STEWRD-REQ-60` (FR-61), `STEWRD-REQ-61` (FR-62) and `STEWRD-REQ-63` (FR-64). Restored on the evidence of `archive-v6/epics.md` line 11531, the archived Story 159.2's `**FR/AD:**` field: spec-pyforge-steward CAP-188 (the environment and its tasks), spec-pyforge-steward CAP-190 (the pinning) and spec-pyforge-steward CAP-187 (

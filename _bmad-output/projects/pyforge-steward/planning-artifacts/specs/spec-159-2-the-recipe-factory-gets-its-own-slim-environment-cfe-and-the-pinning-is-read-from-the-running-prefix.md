---
title: '159.2: the recipe factory gets its own slim environment, cfe, and the pinning is read from the running prefix'
type: 'chore'
created: '2026-12-03'
status: 'done'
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
  - _bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-pyforge-steward/SPEC.md
  - _bmad-output/projects/pyforge-steward/planning-artifacts/epics.md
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

- spec-pyforge-steward CAP-188 (the environment and its tasks) and CAP-190 (the pinning); works with CAP-5, CAP-151 and CAP-175 and with `spec-pyforge-mason`; no AD moves.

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

- Capabilities: spec-pyforge-steward CAP-188 and CAP-190; no AD moves.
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

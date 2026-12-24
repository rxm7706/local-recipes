---
name: "conda-smithy-recipe-lint-conda-forge-at-the-pinned-conda-smi"
description: "conda-smithy 2026.12.2 rejects bot.inspection update-grayskull in a recipe conda-forge.yml; update passes"
metadata:
  type: feedback
---

`conda-smithy recipe-lint --conda-forge` at `conda-smithy==2026.12.2`, the pin of that date (`CFE_CONDA_SMITHY_SPEC`; 2026.12.22 since 2026-12-23), reds `bot.inspection: update-grayskull` in a recipe-folder `conda-forge.yml` ("is not valid under any of the given schemas"), and `validate` fails on the same lint. `inspection: update` passes.

**Why:** on 2026-12-23 `recipes/bmad-method` failed `validate` and the CI-parity lint on that line alone. The lint reads the bot schema (`conda_forge_tick/cf_tick_schema.json`, which conda-smithy 2026.12.22 fetches from the `main` branch of conda-forge/conda-forge-bot) when it runs, whatever conda-smithy version is pinned, and that schema lists `hint`, `update` and `disabled`; `hint-all`, `hint-grayskull`, `update-all` and `update-grayskull` left it. The estate change was made the same day: the 2,999 `recipes/*/conda-forge.yml` files that carried a retired value moved to `update` or `hint`, the skill's renderer (`.agents/skills/conda-forge-expert/scripts/_cfy_template.py`) writes only those two, and the skill's reference names the three.

**How to apply:** write `update` for a noarch:python recipe and `hint` for any other. When the lint reds a `bot.inspection` value again, compare the vendored schema (`.agents/skills/conda-forge-expert/tests/fixtures/conda_smithy/cf_tick_schema.json`) with the live file first: the schema moves without a conda-smithy release.

Enforcement: detector — .agents/skills/conda-forge-expert/tests/meta/test_recipe_conda_forge_yml_bot_inspection.py

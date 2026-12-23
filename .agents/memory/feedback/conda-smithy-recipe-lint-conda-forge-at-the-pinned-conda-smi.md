---
name: "conda-smithy-recipe-lint-conda-forge-at-the-pinned-conda-smi"
description: "conda-smithy 2026.12.2 rejects bot.inspection update-grayskull in a recipe conda-forge.yml; update passes"
metadata:
  type: feedback
---

`conda-smithy recipe-lint --conda-forge` at the pinned `conda-smithy==2026.12.2` (`CFE_CONDA_SMITHY_SPEC`) reds `bot.inspection: update-grayskull` in a recipe-folder `conda-forge.yml` ("is not valid under any of the given schemas"), and `validate` fails on the same lint. `inspection: update` passes.

**Why:** on 2026-12-23 `recipes/bmad-method` failed `validate` and the CI-parity lint on that line alone; conda-forge/bmad-method-feedstock, re-rendered that day with conda-smithy 2026.12.22, carries `inspection: update`, and the mirror now equals it. 2922 of the 3026 `recipes/*/conda-forge.yml` files still carry `update-grayskull` (`recipes/bmad-loop` reds on it too), and `reference/conda-forge-yml-reference.md` in the conda-forge-expert skill still recommends it.

**How to apply:** when a recipe mirror is touched, diff its `conda-forge.yml` against the feedstock and take the feedstock line. The other recipes and the skill reference are one estate change of their own, not a per-recipe fix; it was not made here.

Enforcement: prose — conda-forge-expert skill, validate and the CI-parity recipe-lint

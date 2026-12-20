---
name: "pixi-exports-a-top-level-activation-env-only-to-environments"
description: "Put a variable a task needs in that task feature's activation.env; no-default-feature envs skip the top level"
metadata:
  type: feedback
---

pixi exports a top-level [activation.env] only to environments that compose the default feature; one declared no-default-feature (pyforge-foundry-full, the station envs) never sees it. On steward Epic 159 the conda-smithy pin sat at the top level, so pyforge-foundry-full, which composes cfe-tasks, ran its lint task with pixi exec --spec "" (found by the independent review). Declare the variable in the activation.env of the feature that holds the tasks that read it ([feature.cfe-tasks.activation.env]), and check it with pixi run --as-is -e <env> printenv <VAR> in every environment that composes that feature.

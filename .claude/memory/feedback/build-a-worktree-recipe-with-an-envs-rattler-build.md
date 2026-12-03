---
name: "build-a-worktree-recipe-with-an-envs-rattler-build"
description: "In a worktree with no cfe env, install cfe for recipe-build, or build with an installed cfe env's rattler-build and both variant configs"
metadata:
  type: feedback
---

`recipe-build` (`pixi run -e cfe recipe-build`) runs `.claude/scripts/conda-forge-expert/native-build.sh`, which reads the conda-forge pinning file from the running environment's prefix (`$CONDA_PREFIX/conda_build_config.yaml`), so it works in any worktree that has installed the `cfe` environment (about 1.9 GB). Until 2026-12-03 (steward Epic 159) the script looked under `PIXI_PROJECT_ROOT` or the git toplevel (`<checkout>/.pixi/envs/local-recipes/conda_build_config.yaml`) and failed in a worktree that had not installed the 10 GB `local-recipes` environment. In a worktree without `cfe`, build with an installed `cfe` environment's `rattler-build`, from the worktree cwd, on absolute paths:

```
<primary>/.pixi/envs/cfe/bin/rattler-build build --recipe <wt>/recipes/<name>/recipe.yaml --variant-config <wt>/.ci_support/linux64.yaml --variant-config <primary>/.pixi/envs/cfe/conda_build_config.yaml --output-dir <wt>/build_artifacts/linux64
```

with `PATH` prefixed by that environment's `bin/`; `rattler-build test --package-file` takes the same form.

**Why:** on 2026-10-31 (PR #2343) a recipe bump done from a steward workspace worktree would have failed in `recipe-build` on the missing pinning file.

**How to apply:** do not reach the primary's environment through `pixi run --manifest-path <primary>/pixi.toml`, which runs the task from the primary's root (`.claude/memory/feedback/never-run-pixi-manifest-path-of-the-primary-from-a-worktree.md`); call the binary directly and keep every path absolute.

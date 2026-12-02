---
name: "build-a-worktree-recipe-with-an-envs-rattler-build"
description: "In a worktree with no local-recipes env, build with that env's rattler-build and both variant configs, not recipe-build"
metadata:
  type: feedback
---

`recipe-build` runs `.claude/scripts/conda-forge-expert/native-build.sh`, which looks for the conda-forge pinning file under `PIXI_PROJECT_ROOT` or the git toplevel (`<checkout>/.pixi/envs/local-recipes/conda_build_config.yaml`), so it fails in a worktree that has not installed the 10 GB `local-recipes` environment. Build with an installed environment's `rattler-build`, from the worktree cwd, on absolute paths:

```
<primary>/.pixi/envs/local-recipes/bin/rattler-build build --recipe <wt>/recipes/<name>/recipe.yaml --variant-config <wt>/.ci_support/linux64.yaml --variant-config <primary>/.pixi/envs/local-recipes/conda_build_config.yaml --output-dir <wt>/build_artifacts/linux64
```

with `PATH` prefixed by that environment's `bin/`; `rattler-build test --package-file` takes the same form.

**Why:** on 2026-10-31 (PR #2343) a recipe bump done from a steward workspace worktree would have failed in `recipe-build` on the missing pinning file.

**How to apply:** do not reach the primary's environment through `pixi run --manifest-path <primary>/pixi.toml`, which runs the task from the primary's root (`.claude/memory/feedback/never-run-pixi-manifest-path-of-the-primary-from-a-worktree.md`); call the binary directly and keep every path absolute.

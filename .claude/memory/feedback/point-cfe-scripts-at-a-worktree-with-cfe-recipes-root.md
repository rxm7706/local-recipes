---
name: "point-cfe-scripts-at-a-worktree-with-cfe-recipes-root"
description: "A CFE script confines recipe paths to its own checkout's recipes/; run the worktree's copy or set CFE_RECIPES_ROOT"
metadata:
  type: feedback
---

The conda-forge-expert scripts that write recipes (`github_updater.py`, the recipe editor, `trigger_build`, `submit_pr`) confine every path through `_path_guard.py` to the `recipes/` of the checkout the script lives in, found by walking up from the script file to the directory that holds both `pixi.toml` and `.claude/`. A script run from the primary checkout therefore refuses a worktree's recipe: "Path must be under <primary>/recipes, got: <worktree>/recipes/...".

**Why:** on 2026-10-31 (PR #2343) a nebari-infrastructure-core bump done from a steward workspace worktree failed its first updater call on the guard.

**How to apply:** run the worktree's own copy of the script (`<worktree>/.claude/skills/conda-forge-expert/scripts/<x>.py`) with an environment's python from the worktree cwd, or export `CFE_RECIPES_ROOT=<worktree>/recipes` for the call. The override is read per call, so nothing leaks into later calls.

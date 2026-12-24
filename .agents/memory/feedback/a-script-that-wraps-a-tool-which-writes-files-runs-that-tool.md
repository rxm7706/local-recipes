---
name: "a-script-that-wraps-a-tool-which-writes-files-runs-that-tool"
description: "Run a wrapped file-writing tool in its own empty folder; install only what that run left there"
metadata:
  type: feedback
---

A script that wraps a tool which writes files runs that tool in an empty folder of its own and installs only what the run left there. It never takes the newest matching file of a shared folder as the tool's result.

**Why:** `_run_rattler_generate` in the conda-forge-expert skill's `recipe-generator.py` ran `rattler-build generate-recipe` inside `recipes/` and took the newest `*/recipe.yaml` there as its result. `generate-recipe luarocks` prints its recipe and writes no file unless `--write-to` names something other than `.` (rattler-build 0.81.0, run on 2026-12-23), so the newest file was a recipe that was already there: the helper rewrote its first line and replaced the `conda-forge.yml` beside it. Comparing the folder before and after the run does not close this either, because a second process may write in a shared folder while the tool runs.

**How to apply:** give the tool a `tempfile.TemporaryDirectory()` as its working directory, read what it wrote there, check each name before it becomes a path (`validate_recipe_name` of the skill's `_path_guard.py`), then write into the shared folder. A run that leaves nothing fails; it is never a reason to look elsewhere for a result. Run the real tool once in a scratch folder to learn whether it writes or prints: its `--help` did not say.

Enforcement: detector — .agents/skills/conda-forge-expert/tests/unit/test_rattler_generate_confinement.py

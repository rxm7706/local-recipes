---
name: "move-pixi-with-bump-pixi-version-under-pixi-exec"
description: "Move pixi with scripts/bump_pixi_version.py under pixi exec, then run tasks and pushes under the new pixi"
metadata:
  type: feedback
---

To move the workspace's pixi: `pixi exec --spec pixi=<new> --spec python=3.14 -- python scripts/bump_pixi_version.py <new>`, then `pixi exec --spec pixi=<new> -- pixi lock`. `requires-pixi` then refuses an older local pixi, and the pre-push hook runs the pixi on PATH, so run tasks, the preflight and the push under `pixi exec --spec pixi=<new> --` until the machine is updated. bump-pixi-version rewrites registered sites only (scripts/pixi_version_registry.py); unregistered pins (warden's PIXI_VERSION_RANGE and its contract row, test fixtures that fake a version, the mason pilot skill's stated version) surface only in the full preflight. Before moving mason's floor, run `pixi run -e pyforge-mason pyforge-mason-test-slow` (a dry run) for fresh self-hosting evidence.

**Why:** PR #2415 (2026-11-27) moved pixi to 0.85.0.

**How to apply:** Run the full preflight under the new pixi before pushing.

**Source:** archive/.claude/memory/feedback/traps-met-declaring-the-estate-s-python-once-and-moving-pixi.md item (4), item (5), item (10)

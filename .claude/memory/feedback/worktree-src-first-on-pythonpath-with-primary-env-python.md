---
name: "worktree-src-first-on-pythonpath-with-primary-env-python"
description: "When a worktree runs the primary checkout's env python, put the worktree's package src first on PYTHONPATH"
metadata:
  type: feedback
---

A pixi environment installs the estate's path packages editable, pointing at its own checkout: the primary's `.pixi/envs/<env>` imports the primary's package sources, and a worktree's own environment imports the worktree's. A worktree that borrows the primary's environment python (to skip its own first, ten-minute environment build, or because `pixi run --manifest-path` of the primary is off-limits, `.claude/memory/feedback/never-run-pixi-manifest-path-of-the-primary-from-a-worktree.md`) runs and tests the primary's code, not the branch's edits, and a green result proves nothing about the branch.

**Why:** 2026-10-31, steward Stories 118.1 and 118.2 (attended NKP runs from a steward workspace): the steward environment's `_editable_impl_pyforge_steward.pth` resolved to the primary checkout, so the worktree's changes were invisible until `PYTHONPATH` named the worktree's package source. Re-checked 2026-12-02: the primary's `.pth` names the primary's `src/`, a worktree's own environment names the worktree's.

**How to apply:** Prefer the worktree's own environment (`pixi run -e <env> …` from the worktree). When borrowing the primary's interpreter, run from the worktree as cwd and prefix every package you changed: `PYTHONPATH=<worktree>/src/shared/packages/pyforge-steward/src <primary>/.pixi/envs/<env>/bin/python …`. Confirm with `python -c 'import pyforge.steward; print(pyforge.steward.__file__)'` that the path printed is the worktree's.

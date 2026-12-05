---
name: "pyforge-steward-workspace-start-names-the-new-worktree-root"
description: "Start a steward workspace from a short root, never from inside another workspace: pixi-build-python panics on long paths"
metadata:
  type: feedback
---

`pyforge steward workspace start` names the new worktree `<root>-wt-<slug>` after the checkout it runs in. Run from a workspace, the names nest, and `pixi lock` then fails: pixi-build-python panics with `end byte index 18446744073709551614 is out of bounds for string of length 260` (crates/pixi_build_backend/src/tools.rs:463) on a path-dependency package.

**Why:** 2026-12-04, steward Story 163.1: the third nested workspace (`…-161-1-wt-…-162-1-wt-…-163-1`) could not lock, and the same change locked in a workspace one level shallower.

**How to apply:** run `workspace start` from the primary checkout or a session worktree, not from a workspace. If a lock fails with that panic, remove the workspace and start it again from a shorter root.

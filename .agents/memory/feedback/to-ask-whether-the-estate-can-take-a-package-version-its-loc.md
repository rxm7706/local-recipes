---
name: "to-ask-whether-the-estate-can-take-a-package-version-its-loc"
description: "Answer a solve-group question with pixi lock --dry-run on a git-archive copy and a file:// channel pin; the lock stays"
metadata:
  type: feedback
---

To ask whether the estate can take a package version its lock does not hold (an unpublished build, say), `git archive` the commit into a short path outside any checkout, put the built package in a `file://` channel indexed with `python -m conda_index`, add that channel to the feature's `channels` and pin the package to it (`pkg = { version = ">=X", channel = "file://..." }`), then run `pixi lock --dry-run --manifest-path <copy>/pixi.toml`. The solver names the conflicting requirements, and no tracked file or lock moves. A short path avoids pixi-build-python's long-path panic. Used 2026-12-06 for bmad-suite 2026.12.6 against pyforge-marshal's bmad-loop cap (DW-steward-100-15-2).

Related: [[pyforge-steward-workspace-start-names-the-new-worktree-root]] (the long-path panic).

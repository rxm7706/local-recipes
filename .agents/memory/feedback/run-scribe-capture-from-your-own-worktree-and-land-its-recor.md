---
name: "run-scribe-capture-from-your-own-worktree-and-land-its-recor"
description: "Run scribe capture from your own worktree; it writes tracked records into whatever checkout it runs in"
metadata:
  type: feedback
---

Run scribe capture from your own worktree and land its records by a pull request, never from the shared checkout: it writes tracked files under .agents/memory/ of whatever checkout it runs in (`src/shared/packages/pyforge-scribe/src/pyforge/scribe/cli.py`, `_MEMORY_ROOT` is relative to the working directory).

**Why:** AGENTS.md asks every harness to run scribe capture at session close, and AGENTS.md also forbids committing on the shared checkout; run there, the capture leaves uncommitted tracked files on main for the next session to trip over (2026-10-02 and 2026-10-06).

**How to apply:** at session close, open or reuse a worktree, run pixi run --frozen -e pyforge-guild scribe capture there, and commit with git -C <worktree>.

Enforcement: prose — this record

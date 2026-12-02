---
name: "failed-git-worktree-remove-still-deregisters"
description: "After a failed git worktree remove, run git worktree list: git drops the registration even when the delete fails"
metadata:
  type: feedback
---

A `git worktree remove` that fails partway (`Permission denied` on read-only files) has already deleted the worktree's admin entry under `.git/worktrees/`. The directory stays on disk, `git worktree list` no longer shows it, and a retry fails with the misleading `fatal: '<path>' is not a working tree`, which reads like a wrong path rather than a half-removed tree that no git command will mention again.

**Why:** 2026-07-26, moving four loop homes: a Go module cache under `build_artifacts/` held 51,147 read-only entries (Go marks its cache read-only; conda and rattler build directories do the same) and the remove stopped half-way, leaving a multi-GB directory git could no longer see. Re-checked 2026-12-02 on git 2.53.0 with a read-only directory in a scratch worktree: exit 255, the registration gone, the retry answers "is not a working tree".

**How to apply:** Make the tree writable first (`chmod -R u+w <path>`). After any failed remove, run `git worktree list`: still listed means a real failure, so fix the cause and retry; not listed means an orphan directory, so delete it by its literal absolute path. Do not follow with a bare `git worktree prune`: it drops every registration whose directory is missing, not only this one (steward's `_unregister_worktree` in `src/shared/packages/pyforge-steward/src/pyforge/steward/workspace.py` documents that loss). `python scripts/worktree_sweep.py` lists such leftover agent worktree directories as `ORPHAN-DIR`.

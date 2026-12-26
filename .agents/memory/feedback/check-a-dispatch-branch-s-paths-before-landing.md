---
name: "check-a-dispatch-branch-s-paths-before-landing"
description: "Before landing a dispatch branch, list every path it changes and restore each one outside the story's scope"
metadata:
  type: feedback
---

A dispatch session's auto-checkpoint commits every changed path in its worktree, whoever wrote it, so a dispatch branch can carry files that are not the story's work. Before landing or re-landing one by hand, list what it changes against main and put every out-of-scope path back to main's version.

**Why:** on 2026-09-29 a checkpoint of steward 75.1 committed 38 `.mypy_cache` files (42.5 MB) from the doctor package, because the `.gitignore` negation `!src/**/packages/*/**` re-included them (main now re-ignores tool caches after the negation, `.gitignore` lines 544-550). On 2026-10-08 marshal 47.2's checkpoint absorbed two other stations' chain files, `pixi.toml` and a steward the initiative ticket; a shared git stash popped by another session was the leading suspect. `src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/worktree_checkpoint.py` still commits all uncommitted paths.

**How to apply:** on the branch, run `git diff --name-only $(git merge-base origin/main HEAD) HEAD` and `git log --name-only origin/main..HEAD | grep -c _cache`. Restore each out-of-scope path with `git checkout origin/main -- <path>` (`git rm` when main lacks it) and commit; a co-governor memlog reconcile entry is in scope. If the checkpoints are unpushed and the supervisor is still running, pause it with `kill -STOP <pid>`, rewrite with `git reset --soft <clean parent>` and `git commit -C <last commit>`, check the tree SHA is unchanged, then `kill -CONT <pid>`.

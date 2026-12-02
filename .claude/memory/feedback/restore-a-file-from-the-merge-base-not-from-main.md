---
name: "restore-a-file-from-the-merge-base-not-from-main"
description: "Revert a file on a branch from git merge-base origin/main HEAD, never with git checkout main -- <path>"
metadata:
  type: feedback
---

`git checkout main -- <path>` takes the file as `main` is now, not as it was when the branch forked. When another session or agent has merged to `main` since, the "revert" silently imports their changes to that file into your commit, and nothing in the command's output says so.

**Why:** 2026-09-07, PR #1080: while the batch branch was open, PR #1079 merged and moved `main`; `git checkout main -- pixi.toml` pulled in three unrelated tasks (`tea-test-review`, `bmad-render-config-ambiguity-check`, `frozen-path-changed-check`), caught only by diffing against the merge-base. The same cause makes `git diff main..HEAD` list the other session's additions as hundreds of spurious deletions, which is a comparison artifact, not damage.

**How to apply:** `BASE=$(git merge-base origin/main HEAD)`, then `git checkout "$BASE" -- <path>`, then `git diff "$BASE" HEAD -- <path>` must be empty. Compare a branch with `git diff origin/main...HEAD` (three dots, from the merge-base). Before reading a two-dot diff, check whether `main` moved: compare `git rev-parse origin/main` with `git merge-base origin/main HEAD`.

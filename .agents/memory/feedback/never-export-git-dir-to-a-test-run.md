---
name: "never-export-git-dir-to-a-test-run"
description: "Never export GIT_DIR to a test run, and unset it in any hook that runs a suite; a git init re-inits the real repo"
metadata:
  type: feedback
---

With `GIT_DIR` exported, every `git init <tmp>` a test suite runs re-initialises the exported git directory instead of creating a fresh repository. From a worktree that writes `core.bare = true` into the shared `.git/config` (every worktree of the checkout then fails with "must be run in a work tree") and rewrites the worktree's `HEAD` to `refs/heads/main`, so the next `git reset --soft` moves `main`. Git exports `GIT_DIR`, `GIT_WORK_TREE`, `GIT_INDEX_FILE` and `GIT_PREFIX` to every hook, so a hook that runs a suite meets the same trap.

**Why:** 2026-09-20, steward Story 66.2: `GIT_DIR=$(git rev-parse --git-dir) pytest …`, run to reproduce a hook, re-initialised the real repository. `scripts/pre_push_preflight.sh` now unsets git's locator variables before any suite runs, and `tests/scripts/test_lint_types_gate.py` pins that line.

**How to apply:** Never set `GIT_DIR` or `GIT_WORK_TREE` for a test run. A new hook that runs a suite starts with `unset GIT_DIR GIT_WORK_TREE GIT_INDEX_FILE GIT_PREFIX GIT_COMMON_DIR GIT_OBJECT_DIRECTORY`. To repair: `git config core.bare false`; read `git reflog show main` and `git update-ref refs/heads/main <sha>` back to the right commit; write `ref: refs/heads/<branch>` into the worktree's `HEAD` under `.git/worktrees/<name>/`.

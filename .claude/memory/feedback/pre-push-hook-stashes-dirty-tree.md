---
name: "pre-push-hook-stashes-dirty-tree"
description: "A push from a dirty worktree stashes unstaged changes while the hook runs; push a committed tip from a clean tree"
metadata:
  type: feedback
---

A `git push` from a worktree with unstaged changes runs pre-commit's `pre-push` stage, which stashes every unstaged tracked change, runs the hook, then restores it. `PYFORGE_PREFLIGHT_SKIP=1` only makes the hook body exit fast; the stash and restore still happen.

**Why:** on 2026-11-12 a push ran while another agent was mid station-tests in the same worktree; for the hook's duration those tests could read the HEAD version of 36 files, and a write landing in that window can conflict with the restore.

**How to apply:** while another agent works in a worktree, push its committed tip from a clean detached worktree (`git worktree add --detach <scratch> <sha>`, push `<sha>:refs/heads/<branch>`, remove it), or push only when no agent is running. Distrust a test verdict produced during a push.

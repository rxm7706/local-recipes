---
name: "commit-in-a-worktree-with-git-dash-c"
description: "From a primary-cwd session commit with git -C <worktree> commit; push with cd <worktree> && git push origin <branch>"
metadata:
  type: feedback
---

The session hook reads the session's cwd, not the worktree: `cd <worktree> && git commit` is refused as a commit on the primary checkout, and `git -C <worktree> push` is refused as an unresolvable remote. Use `git -C <worktree> commit` and `cd <worktree> && git push origin <branch>`.

**Why:** 2026-11-25 and PR #2395 (2026-11-26).

**How to apply:** Pick the form by verb; never route around a refusal.

**Source:** archive/.claude/memory/feedback/traps-met-closing-fifteen-named-blocker-rows-in-one-change-2.md item (1), archive/.claude/memory/feedback/traps-met-minting-one-herald-capability-with-a-docs-only-sto.md item (2)

---
name: "prove-a-rebased-backup-landed-with-git-cherry"
description: "Prove a rebased backup branch landed with git cherry -v main <branch>, then diff its content against the landed tip"
metadata:
  type: feedback
---

`git merge-base --is-ancestor <tip> refs/remotes/origin/main` proves an ordinary branch landed. A pre-rebase backup branch has rewritten commits, so use `git cherry -v main <branch>` and then diff its content against the landed tip.

**Why:** 2026-11-26 cleanup of nine worktrees and fourteen remote branches.

**How to apply:** List only branches proven landed for the operator to delete.

**Source:** archive/.claude/memory/feedback/traps-met-cleaning-up-landed-worktrees-and-branches-2026-11.md item (4)

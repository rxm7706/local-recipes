---
name: "in-scripts-worktree-sweep-py-delete-merged-local-branches-an"
description: "worktree_sweep --execute removes every DELETE worktree too; read the dry run before adding a branch flag to it"
metadata:
  type: feedback
---

In scripts/worktree_sweep.py, --delete-merged-local-branches and --prune-home-remotes act only under --execute, and --execute also removes every worktree the dry run marks DELETE, removes orphan directories and retires promoted engine scratch. A request to delete only the merged local branches, or only to prune the loop-home remotes, is not a licence to run --execute unread: run the dry run with the same flags first, read every DELETE row, and run --execute only when each removal is also wanted. --remote --execute returns before any local work and acts on origin branches alone. Pruning the loop-home remotes alone needs no sweep: --prune-home-remotes runs git remote prune on each non-origin remote (git remote lists them), which can be run directly.

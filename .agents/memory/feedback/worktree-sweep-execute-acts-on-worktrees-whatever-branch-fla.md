---
name: "worktree-sweep-execute-acts-on-worktrees-whatever-branch-fla"
description: "worktree_sweep --execute removes every worktree row it acts on; read the whole dry run before adding a branch flag"
metadata:
  type: feedback
---

worktree_sweep --execute acts on worktrees whatever branch flag rides with it. In scripts/worktree_sweep.py, --delete-merged-local-branches and --prune-home-remotes act only under --execute, and --execute also removes every worktree the dry-run footer counts as acted on: DELETE, PRESERVE-THEN-DELETE, DELETE-WORKTREE-KEEP-BRANCH and PRUNE rows, and STALE-LOCK rows whose branch is merged. It also removes empty orphan directories, runs git worktree prune and, with the preserve-refs flag on, retires promoted engine scratch. A request to delete only the merged local branches is therefore not a licence to run --execute unread: run the dry run first and read every one of those rows. The dry run does not list the local branches --delete-merged-local-branches would delete (it prints only patch-equivalent names); git branch --merged refs/heads/main lists the candidates, less main, branches checked out in a worktree, protected prefixes and names that are also tags, which the sweep skips. --remote --execute returns before any worktree or local-branch work, though it still writes a manifest and archive tags.

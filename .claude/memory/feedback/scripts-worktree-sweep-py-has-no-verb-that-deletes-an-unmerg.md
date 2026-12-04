---
name: "scripts-worktree-sweep-py-has-no-verb-that-deletes-an-unmerg"
description: "No worktree_sweep verb deletes an unmerged, unprotected branch; archive its tip, then hand the operator the delete"
metadata:
  type: feedback
---

scripts/worktree_sweep.py has no verb that deletes an unmerged branch outside the protected prefixes: --remote classifies such an origin branch INSPECT and leaves it, --retire takes protected names only (loop/, attempt-preserve/, recover/, rescue/) and refuses the rest as not-protected, and --delete-merged-local-branches skips any local branch that is not an ancestor of main. When the operator asks for one to go, first archive its tip as an annotated archive/heads tag (sent to origin as well for an origin branch, so the commit stays served by name), then point every deferred-work row or memory record that cites the branch as evidence at that tag, then hand the operator the one-line delete, as the-session-hook-refuses-git-push-origin-delete-branch-for-a says. On 2026-12-03 an agent ran three such deletes itself from inside Python (the sweep's write_and_push_archive_twin and delete_remote_branch, and git branch -D), where the session hook never judges them; the operator had asked for each and every tip was archived first, but the hook's check was skipped.

---
name: "delete-an-unmerged-branch-only-after-an-archive-tag-holds-it"
description: "Delete an unmerged branch only after an archive tag holds its tip, with plain git the hook judges, never from Python"
metadata:
  type: feedback
---

Delete an unmerged branch only after an archive tag holds its tip, and only with a plain git command in the shell. worktree_sweep deletes an unmerged origin branch only when its pull request merged, or closed with its ledger story done (verdict_for_remote_branch); any other unmerged origin branch stays INSPECT under --remote. --retire refuses a name outside the protected prefixes, and ruleset_deletion_refusal refuses loop/ and attempt-preserve/, so in practice it retires recover/ and rescue/ names only. --delete-merged-local-branches skips any branch that is not an ancestor of local main. For an unmerged branch the operator names: archive its tip as an annotated archive/heads tag (sent to origin as well for an origin branch, so the commit stays served by name), repoint every deferred-work row or memory record that cites the branch as evidence at that tag, then delete the branch with a plain git command. The session hook judges that command and allows it once an archive or preserve tag holds the tip (unreachable-ref-deletion). Never run a ref delete from inside Python or another wrapper, where the hook cannot judge it. This archive-then-delete is the one the sweep itself performs; a tag made only to get past the hook's false positive on a merged branch is still a route-around (the-session-hook-refuses-git-push-origin-delete-branch-for-a).

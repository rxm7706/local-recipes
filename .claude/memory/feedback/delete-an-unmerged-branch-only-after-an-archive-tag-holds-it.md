---
name: "delete-an-unmerged-branch-only-after-an-archive-tag-holds-it"
description: "Delete an unmerged branch only after an archive tag holds its tip, with plain git, never an ad-hoc script"
metadata:
  type: feedback
---

Delete an unmerged branch only after an archive tag holds its tip. When the operator names an unmerged branch that no worktree_sweep verb deletes (the verbs and their verdicts are in docs/how-to/manage-worktrees-with-bmad.md): archive its tip as an annotated archive/heads tag, sent to origin as well for an origin branch so the commit stays served by name, and named without any YYYY-MM-DD date, since preserve_refs refuses a dated refname (refs/tags/archive/heads/durations-probe for durations-probe-2026-11-27, with the full branch name and tip in the annotation); repoint every deferred-work row or memory record that cites the branch as evidence at that tag; then delete the branch with a plain git command in the shell. The session hook judges that command and allows it once an archive or preserve tag holds the tip (unreachable-ref-deletion). Never run the delete from python -c or an ad-hoc script, where the hook cannot judge it; scripts/worktree_sweep.py is the one sanctioned wrapper. This archive-then-delete is the one the sweep itself performs; a tag made only to get past the hook's false positive on a merged branch is still a route-around (the-session-hook-refuses-git-push-origin-delete-branch-for-a).

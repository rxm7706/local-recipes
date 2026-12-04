---
name: "an-archive-heads-tag-name-holds-no-date-preserve-refs-render"
description: "Name an archive/heads tag without the branch's date; preserve_refs refuses any refname holding YYYY-MM-DD"
metadata:
  type: feedback
---

An archive/heads tag name holds no date. preserve_refs.render_archive_heads_ref refuses any refname holding a YYYY-MM-DD date (_DATE_IN_NAME_RE), and worktree_sweep.ensure_local_archive_twin calls it outside any try, so archiving the tip of a dated branch such as durations-probe-2026-11-27 raises PreserveRefNameError before any tag exists. The sweep reaches that call whenever it twins a dated tip that deletion would orphan: a --remote --execute row deleted as "pull request merged" or "pull request closed and ledger story is done" (its tip is not on origin/main), a dated --retire row, and --delete-merged-local-branches on a branch merged into a local main that is not yet on origin. The error escapes main() after the manifest is written and earlier rows are deleted, and the manifest is never updated. Until the sweep catches it, check each dated DELETE candidate with git merge-base --is-ancestor <tip> origin/main before --execute. When archiving by hand, name the tag after the branch with the date dropped (refs/tags/archive/heads/durations-probe) and put the full branch name and tip in the annotation.

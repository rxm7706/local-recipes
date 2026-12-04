---
name: "preserve-refs-render-archive-heads-ref-refuses-any-refname-t"
description: "Name an archive/heads tag without the branch's date; preserve_refs refuses any refname holding YYYY-MM-DD"
metadata:
  type: feedback
---

preserve_refs.render_archive_heads_ref refuses any refname that holds a YYYY-MM-DD date (_DATE_IN_NAME_RE), and worktree_sweep.ensure_local_archive_twin calls it without catching the error. Archiving the tip of a dated branch such as durations-probe-2026-11-27 therefore raises PreserveRefNameError before any tag exists. The sweep's own paths do not reach it today, because they make a twin only for a tip whose deletion would orphan commits and a merged branch orphans none; archiving an unmerged dated branch by hand does reach it. Name the tag after the branch with its date dropped (refs/tags/archive/heads/durations-probe), put the full branch name and tip in the annotation, and delete the branch only after the tag resolves. Seen 2026-12-03.

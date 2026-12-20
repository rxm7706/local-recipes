---
name: "recover-a-deleted-branch-from-the-activity-api"
description: "Recover a deleted origin branch from the repo activity API's before SHA and recreate it with gh api POST git/refs"
metadata:
  type: feedback
---

GitHub's repository activity endpoint records each branch deletion with the ref's `before` SHA, and the refs API recreates the branch at that SHA without a push:

```
gh api 'repos/<owner>/<repo>/activity?activity_type=branch_deletion' --jq '.[] | [.ref, .before] | @tsv'
gh api -X POST repos/<owner>/<repo>/git/refs -f ref=refs/heads/<branch> -f sha=<before>
```

**Why:** on 2026-10-04 a hand-rolled cleanup deleted the station `loop/` branches and 41 `attempt-preserve/` branches; this restored them. A push would have run the pre-push preflight, which has no skip for a ref restore. Local-only tags deleted by `git fetch --prune-tags` are not in that log: they came back from the deleted branch tips the log listed and a SHA a spec had recorded.

**How to apply:** recover before anything prunes the unreachable commits, check each recreated tip against the log, then re-provision each loop home with `marshal init <slug>`, which puts it back on `loop/<slug>`.

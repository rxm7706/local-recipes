---
name: "after-a-bmad-loop-story-lands-sweep-the-dispatch-branches-an"
description: "After a loop story lands, sweep dispatch branches and worktrees for commits off main; a late review pass commits there"
metadata:
  type: feedback
---

After a bmad-loop story lands, sweep the dispatch branches and worktrees for commits that are not on origin/main: the loop's follow-up review pass can run after the pull request merged and its branch was deleted, and it commits into the still-checked-out dispatch worktree, where nothing lands it.

**Why:** atlas 21.6 (2026-08-31) and steward 41.3, 41.4, 42.1, 42.2 and 43.2 (found 2026-09-05): the orphaned commits held reviewer-driven fixes and deferred findings that the deferred-work ledger never saw, while the ledger, story-status and the loop all read the story as done.

**How to apply:** for each dispatch worktree in git worktree list and each remote dispatch branch, list the commits ahead of origin/main and any uncommitted diff; land the survivors as one pull request of cherry-picks, never one per story.

Enforcement: prose — this record

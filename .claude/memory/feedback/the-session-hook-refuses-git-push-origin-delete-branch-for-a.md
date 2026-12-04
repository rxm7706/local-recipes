---
name: "the-session-hook-refuses-git-push-origin-delete-branch-for-a"
description: "When the hook refuses deleting a merged branch, hand the operator the one-line delete; never route around it"
metadata:
  type: feedback
---

The session hook refuses 'git push origin --delete <branch>' for an already-merged branch with 'Cannot resolve this remote branch's tip' even after git fetch origin makes refs/remotes/origin/<branch> resolve and merge-base --is-ancestor proves it is on origin/main (seen 2026-10-07 on steward-free-threading-review after steward workspace clean --merged-only removed the local refs). match_unreachable_ref_deletion resolves the tip in ctx.cwd; the false positive is in that resolution, not in the branch. Do not route around the hook (no update-ref, and no preserve tag made only to get past this false positive on a merged branch): hand the operator the one-line delete; an unmerged tip the operator wants gone is archived first and then deleted as delete-an-unmerged-branch-only-after-an-archive-tag-holds-it says; a fix belongs on steward's chain as a hook story.

Seen again: archive/.claude/memory/feedback/traps-met-cleaning-up-landed-worktrees-and-branches-2026-11.md item (5) (2026-11-26, no PR).

Seen again: archive/.claude/memory/feedback/traps-met-benchmarking-the-preflight-s-core-planning-and-ref.md item (4) (2026-11-27, PR #2442): the hook also refuses deleting a local scratch branch whose tip would orphan commits.

---
name: "security-fixes-get-their-own-independent-review"
description: "Give each fix to security code its own independent review; strip user:password@ before printing a remote"
metadata:
  type: feedback
---

A fix to security code needs its own independent review: the first review of the gitops guard found four holes, and its fixes added a new one, printing the remote URL raw so a token in its userinfo reached the summary. Strip `user[:password]@` before comparing a remote and print host/owner/repo only.

**Why:** PR #2425 (2026-11-27, steward Story 118.9).

**How to apply:** Request a second review after the review fixes land, not only before.

**Source:** archive/.claude/memory/feedback/traps-met-guarding-the-gitops-branch-before-any-cloud-run-20.md item (1)

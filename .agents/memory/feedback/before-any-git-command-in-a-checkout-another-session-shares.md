---
name: "before-any-git-command-in-a-checkout-another-session-shares"
description: "Before any git command in a shared checkout, read its branch; not main means it is another session's: change nothing"
metadata:
  type: feedback
---

Before any git command in a checkout another session shares, read its branch (git rev-parse --abbrev-ref HEAD). Anything but main means the checkout is that session's: run nothing there that moves a ref, and report what you found instead of fixing it.

**Why:** on 2026-09-13 a git pull --ff-only origin main, run to fix a reported staleness, fast-forwarded the other session's branch instead of main, because git pull acts on whatever branch is checked out. The session hook refuses only a commit there (git-commit-guardrail); a pull, merge, rebase, reset or checkout goes through.

**How to apply:** do every edit, commit and rebase in your own worktree. If you did move another session's ref, say so plainly, and read git reflog <branch> for unique commits before deciding anything.

Enforcement: prose — this record

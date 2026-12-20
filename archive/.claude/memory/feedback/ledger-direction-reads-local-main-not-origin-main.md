---
name: "ledger-direction-reads-local-main-not-origin-main"
description: "Check local main against origin/main before acting on a done-but-unmerged WARN; ledger-direction reads local main"
metadata:
  type: feedback
---

Doctor's ledger-direction check compares the tracked ledger with the ledger committed at the local `refs/heads/main`, not `origin/main`. Every worktree shares that ref, and it moves only when someone fast-forwards it, so the check warns `done-but-unmerged` for stories that have landed.

**Why:** after the post-merge sync of #2319 on 2026-10-25, ledger-direction kept warning on landed keys until the primary checkout's main was fast-forwarded. The default is in `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/ledger.py` (`base_ref` defaults to `refs/heads/main`, about line 1074).

**How to apply:** before acting on a done-but-unmerged WARN, run `git fetch origin` and compare `git rev-parse main origin/main`. If they differ, judge the key against `git show origin/main:<ledger path>`; do not edit the ledger to silence the WARN.

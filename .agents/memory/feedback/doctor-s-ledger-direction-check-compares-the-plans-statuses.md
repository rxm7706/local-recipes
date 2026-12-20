---
name: "doctor-s-ledger-direction-check-compares-the-plans-statuses"
description: "Check local main against origin/main before acting on a done-but-unmerged WARN; ledger-direction reads local main"
metadata:
  type: feedback
---

Doctor's ledger-direction check compares the plans' statuses with the plans as committed at the local `refs/heads/main`, not `origin/main`. Every worktree shares that ref, and it moves only when someone fast-forwards it, so the check warns `done-but-unmerged` for stories that have landed.

**Why:** after the post-merge sync of #2319 on 2026-10-25, ledger-direction kept warning on landed keys until the primary checkout's main was fast-forwarded. Since doctor Story 83.5 the check reads each entry's status from its plan through the store adapter and opens no feed file. Its base is in `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/ledger.py`: `gather_direction`'s `base_ref` defaults to `MAIN`, the local `refs/heads/main` (line 1008 on 2026-12-19).

**How to apply:** before acting on a done-but-unmerged WARN, run `git fetch origin` and compare `git rev-parse main origin/main`. If they differ, judge the story against `git show origin/main:<plan path>`; do not edit the plan to silence the WARN (its status moves only through `_bmad/method/scripts/tickets.py`).

Enforcement: prose — this record

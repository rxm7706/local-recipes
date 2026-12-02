---
name: "prove-an-already-landed-claim-before-re-keying-a-story"
description: "Before re-minting a story called poisoned or already landed, check its tracked spec and main for its code"
metadata:
  type: feedback
---

A note that a story key is "poisoned" or "already landed" is a claim, not evidence. Before minting a re-key or filing a deferred-work row for it, read the story's tracked spec status and look for its code on `main`: if the spec is `done` and the symbols its Auto Run Result names are on `main`, the story landed and only its bookkeeping is missing.

**Why:** on 2026-09-20 marshal Story 46.5 was recorded as poisoned by a mislabeled PR; its tracked spec read `done` and its code was on `main`. A re-mint would have built it twice. The fix was replaying `dispatch_land_finalize`, which promotes the ledger from the landing.

**How to apply:** run `git log -S<symbol> origin/main` for the Auto Run Result's named symbols and `git merge-base --is-ancestor <commit> origin/main` for the landing commit. If both hold, run `pixi run -e pyforge-guild python -m pyforge.marshal.dispatch_land_finalize <slug> <key> [<worktree>] --landing-subject "<merge subject>"` instead of re-keying.

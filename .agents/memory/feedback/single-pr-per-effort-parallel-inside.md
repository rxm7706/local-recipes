---
name: "single-pr-per-effort-parallel-inside"
description: "Plan an effort as one integration branch and one PR; run parallel lanes inside it, never a string of small PRs"
metadata:
  type: feedback
---

For a multi-part effort, plan one integration branch and one PR that merges at the end, and parallelize inside it. Do not split an effort into "record the rulings first, build later" PRs: the rulings record, the chain (Dream entry, Spec, stories) and the implementation ride one branch.

**Why:** standing operator ruling, restated on 2026-11-10 ("we always want to try and have a single PR to merge in the end") when a session was preparing a small rulings PR to be followed by a chain PR. It repeats "single pr for all stations / all open items" of 2026-10-26 and the Pages redesign, which landed as one PR, #2240, in October 2026. Every extra PR costs a full preflight, a CI run and a merge round trip. The effort-specific rulings D5 and D25 of 2026-11-29 apply the same rule.

**How to apply:** parallel lanes are extra worktrees cut from the integration branch and merged back into it before the PR, or agents on disjoint files in one worktree with a single writer making every commit; split agents by station. State up front what the one PR will contain. If the effort is too large for one short-lived PR, say so and ask where to cut it: "try" leaves room, but one PR is the default.

---
name: "judge-a-speed-up-against-main-s-files-measured-the-same-day"
description: "Judge a cut against main's files measured the same day, after reading the code's existing sharing"
metadata:
  type: feedback
---

Judge a speed-up against main's files measured the same day on the same machine (median of three, each segment run alone), not against an earlier profile, and read the code's existing sharing before minting the cut. A profile drifts: herald's live half took 1,510 CPU-seconds in the 2026-12-05 profile and 813 on main's files hours later.

**Why:** 2026-12-05, steward Story 117.52's spec assumed each xdist worker recomputed real_derivation(), but Story 117.26 already derived each job once per run; the dispatched cut saved 14% CPU and grew the wall 16%. Its prove-row cut cached fixture histories, the small part (66 of 80 distinct), while node pytest subprocesses were the large one, and the story stopped at the measurement.

**How to apply:** run the module alone on main's files with GIT_TRACE2_EVENT=<dir> (each git process's duration; a /proc sampler misses short git processes) beside the sampler, split the cost before choosing what to cut, and swap main's files into the worktree behind a backup and an EXIT trap that restores them.

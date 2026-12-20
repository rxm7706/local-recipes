---
name: "before-minting-or-dispatching-a-cut-that-skips-or-reuses-wor"
description: "Compute a cut's ceiling from the work no rule can skip before building it"
metadata:
  type: feedback
---

Before minting or dispatching a cut that skips or reuses work, weigh the work it can never skip and stop if one minus that share is below the bar. Steward 117.49 (lane reuse) was built before its ceiling was known: the 34 lanes it must always run, because their tests read origin/main, the branch's diff or the home directory, held 92.5% of the budgeted lane work, so it could never save more than 7.5% (its replay saved 2.6%). Steward 117.50 (test-level reuse) then found 68.9% of test time in tests that start a process, connect or read past the tree, and 23.6% of follow-up lane work outside any test, so its optimistic ceiling was 23.3% against a 50% bar. **Why:** both stories cost a dispatch, a review and a stop record that one weighing pass would have answered. **How to apply:** take weights from a same-day run (a lane's CPU from its own systemd unit), sum the work the cut can never skip, and compare 1 minus that share with the operator's bar before writing the story spec's Approach.

---
name: "prove-a-test-can-fail-before-trusting-it"
description: "Prove a new test can fail: mutate the line it guards, and start concurrency runs from state, not a clock"
metadata:
  type: feedback
---

Check a test can fail before trusting it: the platform-ci-local stub compared a stand-in's pid with its own, which always differ, so its cross-stop check could never fail. Mutate each scheduler or guard line you add and keep only lines a test catches (an unreachable guard was found and removed that way). Concurrency tests that start the second run on a fixed clock need a slow first run; start it on the first run's state (the lock's holder record, or its services up) instead.

**Why:** PR #2407 (2026-11-26) and PR #2423 (2026-11-27).

**How to apply:** Run the new test once against a deliberately broken line.

**Source:** archive/.claude/memory/feedback/traps-met-in-the-second-pass-on-the-preflight-and-ci-time-20.md item (8), archive/.claude/memory/feedback/traps-met-running-doctor-s-speed-budget-test-alone-in-the-pr.md item (3)

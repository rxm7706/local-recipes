---
name: "the-account-runs-at-most-40-ci-jobs-at-once"
description: "Budget about 29 station-test jobs per PR; the account runs at most 40 CI jobs at once across workflows"
metadata:
  type: feedback
---

The account runs at most 40 jobs at once across every workflow. Measure it from all runs of one head SHA (`gh api 'repos/<repo>/actions/runs?head_sha=<sha>'`): 40 ran at the peak, and the other workflows start about 11 jobs beside a PR that runs every station, so 29 is the station tests' budget. Estimate a job with one shard fewer as its overhead (job time less its test step) plus the suite's summed test-step time over the new count.

**Why:** PR #2448 (2026-11-28, steward Stories 117.41-117.44).

**How to apply:** Count shards against the budget before adding any.

**Source:** archive/.claude/memory/feedback/traps-met-fitting-the-station-tests-under-the-account-s-job.md item (2), item (8)

---
name: "pass-pytest-split-options-only-with-more-than-one-shard"
description: "Pass pytest-split options only when a job has more than one shard, and check no shard of any segment is empty"
metadata:
  type: feedback
---

PYTEST_ADDOPTS reaches every pytest segment of a task, so `--splits N` also splits a small second segment, and `duration_based_chunks` can leave a group empty, which exits 5: keep such a segment out of the split (its own step, or PYTEST_ADDOPTS cleared for it), and run every shard as CI does and sum the counts. Never fall back to `--splits 1 --group 1`: pytest-split 0.11.0 fails at `--splits 1` (IndexError when a zero-second test comes after the whole sum), so pass the options only for more than one shard: `PYTEST_ADDOPTS: ${{ strategy.job-total > 1 && format('--splits {0} --group {1} --durations-path=…', strategy.job-total, matrix.group) || '' }}`.

**Why:** PR #2407 (2026-11-26), PR #2419 (2026-11-27) and PR #2448 (2026-11-28, warden-test dispatch 46144823146).

**How to apply:** After any shard change, run each shard locally with CI's options and add up the test counts.

**Source:** archive/.claude/memory/feedback/traps-met-in-the-second-pass-on-the-preflight-and-ci-time-20.md item (6), archive/.claude/memory/feedback/traps-met-sharding-atlas-s-live-half-2026-11-27-pr-2419-stew.md item (1), archive/.claude/memory/feedback/traps-met-fitting-the-station-tests-under-the-account-s-job.md item (1)

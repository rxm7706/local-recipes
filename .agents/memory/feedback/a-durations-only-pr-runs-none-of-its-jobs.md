---
name: "a-durations-only-pr-runs-none-of-its-jobs"
description: "Read a durations-file change on the next PR that touches the station; a durations-only PR runs none of those jobs"
metadata:
  type: feedback
---

A PR that changes only a durations file runs none of the jobs it rebalances (marshal-test did not fire on PR #2442), so its effect shows on the next PR that touches that station.

**Why:** PR #2442 (2026-11-27).

**How to apply:** Note the expected shard times in the PR and check them on the next station PR.

**Source:** archive/.claude/memory/feedback/traps-met-benchmarking-the-preflight-s-core-planning-and-ref.md item (8)

---
name: "read-shard-times-over-several-runs"
description: "Read shard times over at least two runs before calling a shard or a change slow; runner noise is large"
metadata:
  type: feedback
---

Runner noise is large: the same files gave steward's third shard 77 s on one run and 42 s on the next, and marshal's slowest shard moved between shards 2 and 4 over nine runs. Read at least two runs before calling a change better or worse.

**Why:** PRs #2412 (2026-11-27) and #2442 (2026-11-27).

**How to apply:** Compare medians of several runs per shard.

**Source:** archive/.claude/memory/feedback/traps-met-benchmarking-the-preflight-s-core-planning-and-ref.md item (7), archive/.claude/memory/feedback/traps-met-rebalancing-the-live-halves-ci-shards-and-cutting.md item (5)

---
name: "write-durations-files-from-runner-times"
description: "Write tests/durations/*.json from the CI runner's times; a laptop's times do not balance the runner's shards"
metadata:
  type: feedback
---

A durations file written on a laptop does not balance CI shards: the runner took 1.6 times the laptop's seconds for steward's live half and two to three times for herald's built-site tests. Write files from the runner (tests/durations/README.md, steward Story 117.35): on a never-merged scratch branch add `--durations=0 --durations-min=0` to each sharded job's PYTEST_ADDOPTS, dispatch it (`gh workflow run pyforge-station-tests.yml --ref <branch>`), sum each id's setup, call and teardown lines, and dump with `sort_keys=True, indent=4` and no trailing newline. The laptop method (from empty, under the lane's own task with `PYTEST_XDIST_AUTO_NUM_WORKERS=4`, into a new path; herald only after docs-site-install with `HERALD_DOCS_SITE_REQUIRED=1`) is the fallback when no probe run exists. A file goes stale in its weights, not only its keys. If a local four-worker split already shows CI's imbalance, the file is the cause; probe the runner only when the local split is even.

**Why:** Six changes from 2026-11-26 to 2026-11-27 (PRs #2409, #2412, #2438, #2442, #2446). Settled 2026-11-28: PR #2412 kept laptop files because its CI-measured ones did not move the longest shard; tests/durations/README.md now makes the runner method first and the laptop method the fallback.

**How to apply:** Probe, write, then score the file offline (`simulate-a-split-offline-before-pushing-durations`) before committing it.

**Source:** archive/.claude/memory/feedback/traps-met-building-the-remaining-test-and-ci-levers-in-one-c.md item (1), archive/.claude/memory/feedback/traps-met-rebalancing-herald-s-live-shards-and-fixing-its-pa.md item (2), archive/.claude/memory/feedback/traps-met-sharding-platform-ci-s-test-job-and-building-the-l.md item (3), archive/.claude/memory/feedback/traps-met-benchmarking-the-preflight-s-core-planning-and-ref.md item (5), item (6), archive/.claude/memory/feedback/traps-met-rebalancing-the-live-halves-ci-shards-and-cutting.md item (1), item (4)

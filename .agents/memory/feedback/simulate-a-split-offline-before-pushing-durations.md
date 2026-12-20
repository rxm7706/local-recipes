---
name: "simulate-a-split-offline-before-pushing-durations"
description: "Score a durations file offline with pytest-split's duration_based_chunks per && segment before pushing it"
metadata:
  type: feedback
---

pytest-split's `duration_based_chunks` cuts contiguously in collection order, and each `&&` pytest segment of a task splits on its own. Collect the lane's items and their `xdist_group` marks (a trylast `pytest_collection_modifyitems` plugin passed to `pytest.main`), suffix grouped ids `@<group>` as xdist does, run `duration_based_chunks`, and sum each shard's runner seconds. A shard's wall time is at least its heaviest xdist group on one worker, its longest test and its start-up (about 0.71 s per summed second plus 1.2 ms per test on the runner); pytest-split balances sums only.

**Why:** PRs #2412, #2438 and #2446 (2026-11-27): the simulation reproduced CI's split test for test.

**How to apply:** Simulate old and new files; keep the new one only if its longest shard drops.

**Source:** archive/.claude/memory/feedback/traps-met-building-the-remaining-test-and-ci-levers-in-one-c.md item (2), archive/.claude/memory/feedback/traps-met-rebalancing-the-live-halves-ci-shards-and-cutting.md item (2), item (3), archive/.claude/memory/feedback/traps-met-rebalancing-herald-s-live-shards-and-fixing-its-pa.md item (4)

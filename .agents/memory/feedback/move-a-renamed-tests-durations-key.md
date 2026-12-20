---
name: "move-a-renamed-tests-durations-key"
description: "Renaming a test moves its durations key: store its module into an empty path and move only those keys"
metadata:
  type: feedback
---

A renamed test loses its durations key and counts at the file's average. Run its module at the lane's worker count with `--store-durations` into an empty temp path, then move only those keys into the station's file. Fix done story specs whose Verification names the test.

**Why:** PR #2438 (2026-11-27): Story 53.3's Verification named a renamed test.

**How to apply:** Grep `tests/durations/` and the story specs for the old test id when renaming.

**Source:** archive/.claude/memory/feedback/traps-met-rebalancing-herald-s-live-shards-and-fixing-its-pa.md item (6)

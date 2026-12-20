---
name: "add-pytest-split-to-a-newly-sharded-feature"
description: "Add pytest-split to a newly sharded station's pixi feature; only CI runs sharded and sees it missing"
metadata:
  type: feedback
---

The local preflight runs every suite unsharded, so only CI sees a missing plugin: "unrecognized arguments: --splits --group --durations-path" (exit 4). Add `pytest-split` to the station's feature when its job gains a matrix; `pixi lock` at the pinned pixi adds only that package and environment.yaml does not move.

**Why:** PR #2446 (2026-11-27).

**How to apply:** Grep the station's feature for pytest-split when adding a shard matrix.

**Source:** archive/.claude/memory/feedback/traps-met-building-the-remaining-test-and-ci-levers-in-one-c.md item (4)

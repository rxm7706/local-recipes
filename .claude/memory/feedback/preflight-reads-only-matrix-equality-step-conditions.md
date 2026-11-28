---
name: "preflight-reads-only-matrix-equality-step-conditions"
description: "Write a step if: as matrix.<key> == '<value>' only; preflight selection understands no other form"
metadata:
  type: feedback
---

The preflight selection understands only `matrix.<key> == '<value>'` as a step `if:`. Not every pixi task in a workflow step is a preflight lane (kedro-catalog-check is not): read the journal's selection before claiming a lane moves. When a step moves to another job, check that the new job's trigger paths hold the old one's.

**Why:** PR #2448 (2026-11-28).

**How to apply:** Read `.steward/preflight-runs.jsonl` for the selection after a workflow edit.

**Source:** archive/.claude/memory/feedback/traps-met-fitting-the-station-tests-under-the-account-s-job.md item (4)

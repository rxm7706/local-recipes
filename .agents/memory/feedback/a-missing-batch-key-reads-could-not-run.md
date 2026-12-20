---
name: "a-missing-batch-key-reads-could-not-run"
description: "When reading a batch result keyed by name, treat a missing key as could-not-run, never as pass"
metadata:
  type: feedback
---

When a caller reads a batch result keyed by name, a key the batch left out must read could-not-run, never pass by omission.

**Why:** PR #2436 (2026-11-27, doctor Story 69.1).

**How to apply:** Iterate over the expected names, not over the result's keys.

**Source:** archive/.claude/memory/feedback/traps-met-making-the-chain-currency-sweep-scan-the-fleet-onc.md item (8)

---
name: "gh-run-commands-need-the-full-sha"
description: "Pass the full SHA to gh run list --commit; gh run rerun <run> --failed re-runs only the failed jobs"
metadata:
  type: feedback
---

`gh run list --commit <sha>` matches only a full 40-character SHA. A check's link carries its job id. `gh run rerun <run> --failed` re-runs only the failed jobs of a run.

**Why:** PR #2431 (2026-11-27).

**How to apply:** Resolve `git rev-parse HEAD` before querying runs.

**Source:** archive/.claude/memory/feedback/traps-met-cutting-ci-s-checkout-and-pixi-setup-and-a-herald.md item (9)

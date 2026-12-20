---
name: "measure-a-detectors-gain-inside-detectors-ci"
description: "Measure a detector's speed-up inside detectors-ci, not alone; serial git greps contend with the other detectors"
metadata:
  type: feedback
---

A detector's time alone is not its time inside detectors-ci: capability-effect took 15.6 s alone and 76.7 s inside the aggregate, where its 45 serial whole-tree git greps contended with the other detectors. Running a project's uncached greps in a ThreadPoolExecutor (at most 8), each with its own cache dict merged afterwards, gave 6.8 s alone and 10.1 s inside, with the same 901 finding lines.

**Why:** PR #2421 (2026-11-27).

**How to apply:** Time the change in `pixi run -e pyforge-guild detectors-ci`, and compare finding lines.

**Source:** archive/.claude/memory/feedback/traps-met-building-the-remaining-test-ci-and-preflight-lever.md item (2)

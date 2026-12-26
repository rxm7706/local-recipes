---
name: "judge-preflight-load-by-summed-cpu-seconds"
description: "Judge preflight speed by the lanes' summed cpu_seconds in .steward/preflight-runs.jsonl, not wall time"
metadata:
  type: feedback
---

The journal `.steward/preflight-runs.jsonl` records each lane's `cpu_seconds`, `xdist_workers`, `start_offset` and `seconds`. Measure a lane's work as its CPU seconds, never seconds times workers (that product grows with every worker a lane cannot use). A full run is CPU-bound: utilisation is sum(cpu_seconds) / (total seconds x cores), and the same tests take up to 40 % more CPU from one run to the next on this 16-thread laptop. Read the scheduler and the journal before assuming oversubscription; compare runs by summed lane CPU seconds before blaming code or the scheduler.

**Why:** PRs #2405, #2407, #2442 and #2448 (2026-11-26 to 2026-11-28).

**How to apply:** Sum cpu_seconds per run from the journal before and after a change.


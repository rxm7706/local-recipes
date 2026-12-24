---
name: "a-timing-test-that-goes-red-while-the-machine-is-loaded-is-r"
description: "A timing test red under machine load is re-run alone on a quiet machine before it is treated as a code fault"
metadata:
  type: feedback
---

A timing test that goes red while the machine is loaded is re-run alone on a quiet machine before anyone treats it as a code fault: doctor's speed budget (`src/shared/packages/pyforge-doctor/tests/unit/test_check_speed_budget.py`) and steward's preflight concurrency test (`src/shared/packages/pyforge-steward/tests/unit/test_preflight_concurrency.py`) both stretch under parallel lanes and dispatches.

**Why:** doctor's five-second budget failed under six or more concurrent dispatches (2026-10-10) and under the preflight's parallel lanes; its test now judges CPU time, a median of five runs after a warm-up, and still loses margin under load. Agents have "fixed" code that was not broken.

**How to apply:** re-run the single test with nothing else running; if it passes there, report it as load, not a regression. When the machine cannot be quieted (another session's suites are running), time the same check on a detached worktree of the merge base in the same minute, with the branch's own environment: equal times mean load. On 2026-12-24 `doctor check` took 8.4 s of CPU on a branch and 8.6 to 8.9 s on its merge base at a load average of 35 on 16 cores.

Enforcement: prose — this record

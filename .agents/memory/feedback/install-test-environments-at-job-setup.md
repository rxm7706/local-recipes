---
name: "install-test-environments-at-job-setup"
description: "Install a pixi environment a suite needs at job setup, not in a fixture mid-suite under a lock"
metadata:
  type: feedback
---

A fixture that installs a pixi environment mid-suite under a file lock holds every xdist worker that reaches it. Find it from a `pytest -v` log, timing each `[gwN]` line against that worker's previous one. Install the environment at setup instead (`setup-pixi` `environments: a b` with a cache key of its own; a composite action takes them as inputs whose defaults keep other callers unchanged). The cache entry is written only on a push to main, so the first branch run installs from scratch.

**Why:** PR #2448 (2026-11-28).

**How to apply:** Keep the lock fixture as a guard; make it find the environment already installed.

**Source:** archive/.claude/memory/feedback/traps-met-fitting-the-station-tests-under-the-account-s-job.md item (6)

---
name: "mark-opt-in-ci-jobs-dispatch-pause-only"
description: "Mark every ci-surfaces.yaml row of an opt-in job dispatch: pause-only, then check with a bare gh workflow run"
metadata:
  type: feedback
---

In `docs/governance/ci-surfaces.yaml` a job's default dispatch fragment renders `dispatch || (pause && inner)`, which lets every manual run past the job's own input check: a bare manual Platform CI run ran both portability smokes, air-gap-parity and build-platform-image. An opt-in job takes `dispatch: pause-only`, rendering `(dispatch || pause) && inner`. The render keeps one row per (workflow, job) and the last row wins, so mark every row of the job.

**Why:** PR #2446 (2026-11-27).

**How to apply:** After the change, run a bare `gh workflow run <workflow>` and confirm the opt-in jobs skip.

**Source:** archive/.claude/memory/feedback/traps-met-building-the-remaining-test-and-ci-levers-in-one-c.md item (9)

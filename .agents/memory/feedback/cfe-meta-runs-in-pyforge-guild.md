---
name: "cfe-meta-runs-in-pyforge-guild"
description: "Replay a CI lane locally in the exact pixi env its workflow job names; cfe-meta is pyforge-guild test-ci-meta"
metadata:
  type: feedback
---

To replay a CI lane locally, read the workflow job's `environments:` and `pixi run -e` lines and use exactly that environment. The CFE regression net's pull-request lane, job `cfe-meta` in `.github/workflows/cfe-regression-net.yml`, runs `pixi run --frozen -e pyforge-guild test-ci-meta`; only the full `test-ci` net, which runs on pushes to main, uses `-e cfe` (`-e local-recipes` until 2026-12-03, when steward Epic 159 moved the recipe factory to `cfe`).

**Why:** on 2026-11-01 (Dependabot PR #2355) a CFE meta test was replayed with a guessed `-e local-recipes`. In a fresh worktree pixi began installing that 10 GB environment and stalled with pixi at full CPU for 80 minutes; the right lane took 83 s. Steward Story 117.8 had already moved the lane to the Guild environment.

**How to apply:** `grep -n "environments:\|pixi run" .github/workflows/<file>.yml` for the job you are replaying, then run that exact command from the repository root. Never fall back to `-e cfe` for a lane whose job names another environment, and never to `-e local-recipes`, which runs no task since 2026-12-03.

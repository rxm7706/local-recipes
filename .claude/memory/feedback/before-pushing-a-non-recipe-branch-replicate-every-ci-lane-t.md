---
name: "before-pushing-a-non-recipe-branch-replicate-every-ci-lane-t"
description: "Before pushing, run the full-scope pr-preflight and hand-run the lanes it does not cover; read exit codes"
metadata:
  type: feedback
---

Before pushing a non-recipe branch, replicate every CI lane the diff will trigger, locally, and read each verdict from its exit code — never through a pipe. PYFORGE_PREFLIGHT_SCOPE=full pixi run -e pyforge-guild pr-preflight (a bare run follows the flag pyforge.steward.preflight_ci_arbitrates, on in dev, and runs only the touched lanes; corrected 2026-11-28) is the local twin of the four lanes that red a PR (detectors-ci, test-ci, pyforge-station-tests incl. pyforge-core, pyforge-station-coverage-gates); it does not cover container/guild-container, atlas's Chromium/DuckDB/WASM gate (required under CI=1 — run without CI=1 for atlas in a fresh worktree), herald's browser check, or scribe's Postgres (scribe-pg-up first). A pixi.toml change fires all eight station suites in CI, not only the station touched. GitHub Actions is the arbiter, not the debugger: one push per batch of fixes.

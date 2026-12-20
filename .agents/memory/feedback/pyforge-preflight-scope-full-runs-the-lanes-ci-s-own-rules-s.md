---
name: "pyforge-preflight-scope-full-runs-the-lanes-ci-s-own-rules-s"
description: "A full pr-preflight runs the lanes CI's rules select for the diff, not every lane; prove a new lane by a test"
metadata:
  type: feedback
---

`PYFORGE_PREFLIGHT_SCOPE=full` runs the lanes CI's own rules select for the branch's diff, not every lane of `pr-preflight-lanes`. The selection (`preflight_ci.select_lanes`) reads each workflow's path filters, its `changes` job and each job's `if:`; a touched run (`touched_cut`) then narrows that set further. So a lane whose workflow the diff does not fire stays out of a full run too, and is journaled as not selected.

**Why:** planning steward Story 117.48 (2026-12-04), the brief said "the full-scope pr-preflight always runs" the new `test-ci` lane. It runs only when the diff fires `cfe-regression-net.yml`'s `on.push` paths, as `main` would: a docs-only diff runs no full net, under either scope.

**How to apply:** when a change should make the preflight run a lane, make the lane's CI counterpart fire for the diff (a step that runs `pixi run <task>`, or a `local_twin` row in `docs/governance/ci-surfaces.yaml`), and prove it with a selection test (`src/shared/packages/pyforge-steward/tests/unit/test_preflight_selection.py`). Never promise "the full preflight always runs X".

Enforcement: prose — this record

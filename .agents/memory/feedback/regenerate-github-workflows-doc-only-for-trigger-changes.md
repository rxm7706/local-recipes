---
name: "regenerate-github-workflows-doc-only-for-trigger-changes"
description: "Run docs-github-workflows when a workflow's path triggers change; with no trigger change it writes nothing to revert"
metadata:
  type: feedback
---

A change to a workflow's path triggers makes `docs/reference/github-workflows.md` stale, and detectors-ci reds on docs-currency: run `pixi run -e pyforge-guild docs-github-workflows` in the same change and commit the page with it. With no trigger change the generator writes nothing (its body is unchanged), and it never writes `docs/map.yaml` (doctor Story 30.6, 2026-12-17), so there is nothing to revert.

**Why:** PR #2434 (2026-11-27) and PR #2448 (2026-11-28), when a run with no trigger change still rewrote the stamps in the page and in `docs/map.yaml`; doctor Story 30.6 stopped both writes.

**How to apply:** after a trigger edit, run the generator once and keep the page it writes; a run that prints `unchanged (no content change)` needs nothing.

**Source:** archive/.claude/memory/feedback/traps-met-bringing-bmad-scripts-under-the-lint-gate-2026-11.md item (5), archive/.claude/memory/feedback/traps-met-fitting-the-station-tests-under-the-account-s-job.md item (5)

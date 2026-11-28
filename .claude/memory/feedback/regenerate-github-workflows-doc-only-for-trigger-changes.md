---
name: "regenerate-github-workflows-doc-only-for-trigger-changes"
description: "Run docs-github-workflows when a workflow's path triggers change; revert its stamp-only rewrites when they do not"
metadata:
  type: feedback
---

A change to a workflow's path triggers makes `docs/reference/github-workflows.md` stale, and detectors-ci reds on docs-currency: run `pixi run -e pyforge-guild docs-github-workflows` in the same change. With no trigger change the generator rewrites only the stamps in that page and in `docs/map.yaml`; revert those two files.

**Why:** PR #2434 (2026-11-27) and PR #2448 (2026-11-28).

**How to apply:** Diff the regenerated page: keep it only when a trigger line moved.

**Source:** archive/.claude/memory/feedback/traps-met-bringing-bmad-scripts-under-the-lint-gate-2026-11.md item (5), archive/.claude/memory/feedback/traps-met-fitting-the-station-tests-under-the-account-s-job.md item (5)

---
name: "tea-lens-writes-test-review-md-at-repo-root"
description: "Pass --output to tea-test-review or delete its test-review.md; by default it writes the report at the repo root"
metadata:
  type: feedback
---

The `tea-test-review` CLI (`pixi run -e pyforge-guild tea-test-review`, the TEA lens of a bmad-review run; `-e local-recipes` until 2026-12-03) writes its markdown report to `--output`, which defaults to `test-review.md` under `--project-root`, the cwd. That is beside the `--json` verdict file a lens deletes. The report is not gitignored, so `git add -A` stages it and spec-surface-check fails: "ungoverned: fail -- test-review.md: no spec surface and no allowlist entry".

**Why:** on 2026-10-29 the loop-4 review of PR #2274 ran the lens, staged everything, and spec-surface-check redded on the stray report.

**How to apply:** pass `--output <scratch>/test-review.md` (it must differ from the `--json` path), or run `git status --short` before staging and delete `test-review.md`. If it was already staged, `git rm --cached test-review.md`, re-stamp and re-run spec-surface-check.

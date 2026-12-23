---
name: "after-dispatch-land-finalize-marks-a-landed-story-s-plan-don"
description: "After marshal marks a landed story done, regenerate docs/reference/roadmap.md in a follow-up PR: main is red until then"
metadata:
  type: feedback
---

After `dispatch_land_finalize` marks a landed story's plan `done` on `origin/main`, run `pixi run -e pyforge-guild docs-roadmap` in a fresh worktree and land the page in a follow-up PR. The roadmap lists `built` stories, the mark commit changes only the plan, so `docs-currency` then reds `detectors-ci` on `main` with `docs-currency-generated-stale` on `docs/reference/roadmap.md`, and every branch cut after it inherits the finding.

**Why:** scribe Story 47.1 (PR #8, 2026-12-22): the PR merged at `built` with a green full preflight; marshal's mark `7f51d794` followed, and `detectors-ci` on that tip exited 1 on the roadmap alone. PR #9 regenerated it.

**How to apply:** after each finalize, run `detectors-ci` on the fetched `origin/main` tip before any other push; when the roadmap is the finding, regenerate it with its generator, never by hand.

Enforcement: prose — this record

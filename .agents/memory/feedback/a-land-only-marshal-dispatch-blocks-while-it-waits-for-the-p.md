---
name: "a-land-only-marshal-dispatch-blocks-while-it-waits-for-the-p"
description: "A landing dispatch waits for the PR's checks; never wrap it in a short timeout, which kills it mid-landing"
metadata:
  type: feedback
---

A land-only marshal dispatch blocks while it waits for the pull request's check runs, bounded by the policy's dispatch.landing_check_* keys (`src/shared/packages/pyforge-marshal/src/pyforge/marshal/dispatch_land.py`, `_wait_for_landing_checks`). Never wrap it in a short timeout such as timeout 300: the timeout kills the landing mid-way, after the push and before the merge and promotion.

**Why:** found 2026-10-02 in a deferral burn-down; a killed landing leaves a pushed branch, an open pull request and an unpromoted row.

**How to apply:** run it in the background with its log on disk and read its verdict when it ends.

Enforcement: prose — this record

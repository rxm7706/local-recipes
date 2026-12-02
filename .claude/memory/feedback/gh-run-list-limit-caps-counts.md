---
name: "gh-run-list-limit-caps-counts"
description: "Never count workflow runs or success ratios with gh run list --limit; it returns only the newest N. Read total_count"
metadata:
  type: feedback
---

`gh run list --workflow <file> --limit N` returns the newest N runs. A date filter applied to that output only narrows the capped sample, and even with `--created` the `--limit` still caps what is fetched, with nothing saying the cap was hit. A run count or a success/cancel ratio built from it is silently truncated.

**Why:** on 2026-10-13 a "200 runs in 30 days: 154 cancelled, 46 success" claim for one workflow was off by 6.7x. The Actions API reported 1,342 runs (720 success, 621 cancelled) for the same window; the cap had kept only the last day of activity.

**How to apply:** count with the API and read `total_count`, one call per bucket:

```
gh api "repos/<owner>/<repo>/actions/workflows/<file>.yml/runs?created=%3E%3D<YYYY-MM-DD>&per_page=1" --jq '.total_count'
gh api "repos/<owner>/<repo>/actions/workflows/<file>.yml/runs?created=%3E%3D<YYYY-MM-DD>&per_page=1&status=success" --jq '.total_count'
```

Related: `.claude/memory/feedback/gh-run-commands-need-the-full-sha.md`.

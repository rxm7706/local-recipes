---
name: "check-open-prs-every-event"
description: "After each background event, re-check every open PR you own and merge a green one at once (ruling D2)"
metadata:
  type: feedback
---

After opening a PR, re-read `gh pr list --repo rxm7706/local-recipes --state open` (mergeable, merge state, failing checks) whenever any background task or agent finishes, and merge with `--merge` as soon as one is clean with no failing check. Never park a green PR waiting for a notification.

**Why:** on 2026-10-07 the operator asked twice "what are you waiting on": three PRs sat green while the session waited for CI notifications that never came for them.

**How to apply:** fold a one-shot open-PR read into the routine after every task notification; merge green ones at once; for a conflicting one, merge `origin/main` into its branch and resolve.

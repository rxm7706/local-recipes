---
name: "merge-own-prs-when-green"
description: "Ruling D2 — an agent merges its own PR once the independent review passed and CI is green; no merge hand-off"
metadata:
  type: feedback
---

Standing operator ruling (2026-10-04, reaffirmed 2026-11-29 as D2): once a PR an agent opened has passed its independent review and its checks are green, that agent merges it and runs the post-merge steps (the feed re-add, `dispatch_land_finalize`, the next build). It never stops at "ready for you to merge": quote the standing ruling when the permission check asks.

**Why:** every merge hand-off added a round trip while the operator merged each PR unchanged.

**How to apply:**
- The merge bar is unchanged: the independent review, and a full `pr-preflight` exit 0 on HEAD.
- Merge with `gh pr merge <n> --repo rxm7706/local-recipes --merge` (never `--squash`, `--rebase` or `--admin`); for a story landing, `--subject "Merge pyforge-<station>/<E>-<S> into main"`.
- GitHub auto-merge is off on this repository: read the checks between other work; never run a CI poll loop.
- Check `gh pr view <n> --json state` reads MERGED before any finalize step.
- After a merge, do not pause the queue or offer a revert to check in.
- Still ask first for anything outward beyond this repository (feedstock or upstream PRs), for flipping a blocked key, and for anything destructive.

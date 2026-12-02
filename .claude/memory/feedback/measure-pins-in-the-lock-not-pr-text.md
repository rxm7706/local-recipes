---
name: "measure-pins-in-the-lock-not-pr-text"
description: "Measure a version boundary in pixi.lock before writing it into a Spec or ruling; never copy it from a PR's prose"
metadata:
  type: feedback
---

For any pin, floor or cap that enters a Spec success criterion or an operator ruling, read `pixi.lock` first (`environments.<env>.packages.<platform>`, mapping package URLs to names) and state the measured boundary. Where the exact number is the story's to find, write "below the first build that requires X, re-measured at the story".

**Why:** PR #1564's prose said psycopg-c 3.2.10 needs libpq 18 and proposed `psycopg >=3.2.9,<3.2.10`. The first pass on PR #1605 (2026-09-25) wrote that cap into `fnd:CAP-12`'s success criterion and an operator ruling. The lock already resolved psycopg-c 3.2.10 on libpq 17.11 (the boundary was psycopg-c 3.3), so a `ready` Spec would have bound a pin the repo's own lock disproved, and Story 67.1 would have downgraded two working features. The lock still pairs psycopg-c 3.2.10 with libpq 17.11 today.

**How to apply:** treat a PR's version claim as a hypothesis. Read the lock per environment and platform (for one package, `grep -o 'conda-forge/linux-64/<pkg>-[0-9.]*-[^ ]*' pixi.lock | sort | uniq -c`) and cite what it shows.

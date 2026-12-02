---
name: "check-deletions-against-origin-main-before-pushing"
description: "Before pushing, fetch and list git diff --name-status origin/main deletions; every D must be one you intended"
metadata:
  type: feedback
---

A branch whose last merge of main predates a later landing, or a tree rebuilt onto a newer `origin/main` from an older base, shows that landing's files as deleted, and a squash or rewrite carries the deletion, while the branch's own suites stay green because the branch is self-consistent.

**Why:** on 2026-09-19 (PR #1529) a rebuilt review branch showed doctor Story 23.7's `docs_shelf.py`, its fixtures and its tests as `D` against main while every local suite passed; only the diff against main caught it before the push.

**How to apply:** after `git fetch` and the last merge of `origin/main`, run `git diff --name-status origin/main | grep '^D'` and account for every line before pushing. Restore an unintended one with `git checkout origin/main -- <path>`.

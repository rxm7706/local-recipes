---
name: "run-scribe-recall-from-the-primary-checkout-or-run-scribe-co"
description: "Run scribe recall from the primary checkout: a fresh steward worktree has no compiled graph and answers nothing"
metadata:
  type: feedback
---

Run `scribe recall` from the primary checkout, or run `scribe compile` in the worktree first. The compiled graph is `.claude/data/pyforge-scribe/graph.json` under the checkout's own root, gitignored, so a worktree made by `pyforge steward workspace start` has none and every recall there prints `no grounded answer found`, which reads as 'the team has no record'.

**Why:** scribe Story 47.1 (PR #8, 2026-12-22): recall in the worktree returned no grounded answer for a BMAD v7 question the primary checkout answered with a cited record; `default_store_path` (`pyforge/scribe/compile.py`) resolved to a file that exists only in the primary.

**How to apply:** before trusting `no grounded answer found` in a worktree, check that file exists there; if not, recall from the primary.

Enforcement: prose — this record

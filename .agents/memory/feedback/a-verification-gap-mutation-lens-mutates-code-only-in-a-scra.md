---
name: "a-verification-gap-mutation-lens-mutates-code-only-in-a-scra"
description: "A mutation lens mutates a scratch copy, never the worktree other reviewers or suites read"
metadata:
  type: feedback
---

A verification-gap (mutation) lens mutates code only in a scratch copy of the tree, never in the worktree other review lenses, suites or sessions are reading at the same time.

**Why:** a mutation lens edited the shared review worktree, and five other lenses read the mutant's failures as flakiness or as a concurrent writer; their findings were noise until the edit was found.

**How to apply:** make a detached scratch worktree on disk, point PYTHONPATH at its packages and print the module's __file__ to prove the mutant is the code under test. Every other lens confirms git status is clean before trusting a suite. Related: a-mutation-check-run-in-a-dispatch-worktree-is-not-private-t.

Enforcement: prose — this record

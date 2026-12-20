---
name: "give-each-coverage-run-its-own-coverage-file"
description: "Give each concurrent coverage run in a worktree its own COVERAGE_FILE; they share .coverage otherwise"
metadata:
  type: feedback
---

Concurrent `pyforge-<station>-test` runs, or several agents running `pytest --cov`, in one worktree share the `.coverage` file and clash. Set a private `COVERAGE_FILE` per run (the preflight does this per lane), or use separate worktrees, or run coverage one at a time.

**Why:** 2026-11-24/25 defect and named-blocker changes.

**How to apply:** Export COVERAGE_FILE=<scratch>/.coverage before any parallel coverage run.

**Source:** archive/.claude/memory/feedback/traps-met-closing-eleven-defect-stories-across-eight-station.md item (7), archive/.claude/memory/feedback/traps-met-closing-fifteen-named-blocker-rows-in-one-change-2.md item (9)

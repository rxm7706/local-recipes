---
name: "reproduce-ci-only-failures-in-a-fresh-clone"
description: "Reproduce a CI-only failure in a git clone --no-local with dev tools stripped from PATH"
metadata:
  type: feedback
---

A test that needs a tool on PATH (ruff) or a per-checkout symlink passes inside a dispatch worktree and fails in CI's fresh clone. Reproduce with that tool stripped from PATH and in a `git clone --no-local`.

**Why:** 2026-10-11/12 landings.

**How to apply:** Clone, strip PATH, run the one failing test.

**Source:** archive/.claude/memory/feedback/landing-traps-learned-2026-10-11-12-1-land-through-one-seria.md item (3)

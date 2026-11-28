---
name: "a-dependency-removal-lock-only-removes-records"
description: "After removing dependencies, lock with the pinned pixi and check the lock diff adds no line"
metadata:
  type: feedback
---

Removing dependencies and re-locking with the pinned pixi (never `pixi update`) should only remove records: `git diff pixi.lock | grep '^+' | grep -v '^+++'` must print nothing. An added line means the solve moved something else.

**Why:** PR #2431 (2026-11-27).

**How to apply:** Run the check before committing the lock; if it prints, pin the mover and lock again.

**Source:** archive/.claude/memory/feedback/traps-met-cutting-ci-s-checkout-and-pixi-setup-and-a-herald.md item (4)

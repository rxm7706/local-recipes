---
name: "use-absolute-paths-and-subshells-for-cd"
description: "Use absolute paths and subshells (cd x && …); a broken && chain can run a later cd .. from the wrong root"
metadata:
  type: feedback
---

A broken `&&` chain can run a later `cd ..` from the worktree root, and `git rev-parse --short A B` then fails with 'Needed a single revision'. Use absolute paths and subshells, `(cd x && …)`.

**Why:** PR #2438 (2026-11-27).

**How to apply:** Never chain cd steps across commands that may fail.

**Source:** archive/.claude/memory/feedback/traps-met-rebalancing-herald-s-live-shards-and-fixing-its-pa.md item (9)

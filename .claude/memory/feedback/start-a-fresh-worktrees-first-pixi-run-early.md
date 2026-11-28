---
name: "start-a-fresh-worktrees-first-pixi-run-early"
description: "Start a fresh worktree's first pixi run -e pyforge-guild early; it builds every path package for over ten minutes"
metadata:
  type: feedback
---

In a fresh worktree the first `pixi run -e pyforge-guild …` builds and installs every path package and can take over ten minutes. Start it first, and run no second pixi command in that environment meanwhile.

**Why:** PR #2395 (2026-11-26).

**How to apply:** Kick off `pixi run -e pyforge-guild python -c pass` right after creating the worktree.

**Source:** archive/.claude/memory/feedback/traps-met-minting-one-herald-capability-with-a-docs-only-sto.md item (3)

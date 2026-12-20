---
name: "recover-a-refused-landing-branch"
description: "Recover a refused landing by merging main, unioning memlogs and flags, taking main's baseline, then land-only again"
metadata:
  type: feedback
---

A refused branch is recovered by merging origin/main into it, unioning memlogs and the team-memory hubs main-first, unioning the flag registry key by key, taking main's `scripts/.spec-surface-baseline.json` (then re-stamping your Specs scoped), and re-running the land-only dispatch. A verification refusal needs the branch head to move before land-only engages.

**Why:** 2026-10-07, nine dispatch landings in one day.

**How to apply:** Parse every file you unioned before pushing.

**Source:** archive/.claude/memory/feedback/dispatch-landing-traps-learned-2026-10-07-nine-landings-in-o.md item (3)

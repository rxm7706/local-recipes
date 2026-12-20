---
name: "land-one-story-pr-at-a-time"
description: "Land through one serial lane: merge main, push, wait green, land, wait for the ledger promotion, then the next"
metadata:
  type: feedback
---

Concurrent landings collide on append-only memlogs, generated docs (`docs/how-to/pixi-tasks.md`, `docs/map.yaml`), the spec-surface baseline, the flag registry, ledgers and platform-ci-local's ports, and are refused (MRS-DISP-020/038/056). Land one at a time; regenerate generated docs on conflict (`pixi run -e pyforge-guild docs-pixi-tasks`), never hand-merge them.

**Why:** 2026-10-07 (nine landings) and 2026-10-11/12.

**How to apply:** Queue landings; start the next only after the previous ledger promotion is on main.

**Source:** archive/.claude/memory/feedback/dispatch-landing-traps-learned-2026-10-07-nine-landings-in-o.md item (2), archive/.claude/memory/feedback/landing-traps-learned-2026-10-11-12-1-land-through-one-seria.md item (1)

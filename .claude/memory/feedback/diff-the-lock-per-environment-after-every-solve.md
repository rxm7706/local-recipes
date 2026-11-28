---
name: "diff-the-lock-per-environment-after-every-solve"
description: "Diff pixi.lock per environment and platform after every solve; hold unrelated movers at their locked versions"
metadata:
  type: feedback
---

A re-solve moves more than you asked: a new Python patch moved libsqlite, libexpat, zstd and icu, and through icu nodejs; a nodejs change took bmad-module-skill-forge 2.2.0 to 12.0.0, playwright off the estate's <1.65 line and pnpm. After every `pixi lock`, diff the lock per environment and platform; hold each unrelated mover at its locked version for one lock, then release the pin (pixi keeps what it locked).

**Why:** PR #2415 and PR #2417 (2026-11-27): an unpinned nodejs puller in pyforge-steward took nodejs 22.23.5.

**How to apply:** Read `git diff pixi.lock` grouped by environment before committing a lock.

**Source:** archive/.claude/memory/feedback/traps-met-declaring-the-estate-s-python-once-and-moving-pixi.md item (3), archive/.claude/memory/feedback/traps-met-holding-the-platform-to-one-pixi-one-python-and-on.md item (5)

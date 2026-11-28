---
name: "remove-a-packages-mypy-overrides-together"
description: "Remove all of a package's mypy overrides together to see its real debt; one removal shows only that module"
metadata:
  type: feedback
---

Removing one `[[tool.mypy.overrides]]` entry shows only that module's errors; remove all of a package's overrides together to see the debt (mason: 9 errors in cli, 28 in all).

**Why:** PRs #2400 and #2401 (2026-11-26).

**How to apply:** Measure with all overrides off in a scratch copy, then restore and tighten one module at a time.

**Source:** archive/.claude/memory/feedback/traps-met-renaming-and-then-removing-a-cli-spelling-2026-11.md item (5)

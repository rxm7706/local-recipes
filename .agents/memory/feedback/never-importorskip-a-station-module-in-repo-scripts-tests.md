---
name: "never-importorskip-a-station-module-in-repo-scripts-tests"
description: "Never importorskip a station module in a repo-root scripts test; pyforge-guild lacks atlas and warden"
metadata:
  type: feedback
---

The repo-root scripts lane runs in pyforge-guild, which does not install atlas or warden: a test there that importorskips a station's module skips silently. Hold that station's case in its own suite.

**Why:** PR #2398 (2026-11-26).

**How to apply:** Grep `tests/scripts/` for importorskip of pyforge.<station> when adding a case.

**Source:** archive/.claude/memory/feedback/traps-met-adding-one-option-spelling-across-six-station-clis.md item (4)

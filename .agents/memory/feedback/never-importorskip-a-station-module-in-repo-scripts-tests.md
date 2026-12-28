---
name: "never-importorskip-a-station-module-in-repo-scripts-tests"
description: "Never importorskip a station module in a repo-root scripts test; pyforge-guild lacks atlas's engine"
metadata:
  type: feedback
---

The repo-root scripts lane runs in pyforge-guild, which installs atlas as its front alone, without its `kedro` extra (atlas Story 33.3; warden joined in steward Story 22.2): a test there that importorskips a module of atlas's pipelines skips silently. Hold that station's case in its own suite.

**Why:** PR #2398 (2026-11-26).

**How to apply:** Grep `tests/scripts/` for importorskip of pyforge.<station> when adding a case.

**Source:** archive/.claude/memory/feedback/traps-met-adding-one-option-spelling-across-six-station-clis.md item (4)

Enforcement: prose — this record

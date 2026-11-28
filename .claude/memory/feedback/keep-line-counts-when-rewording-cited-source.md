---
name: "keep-line-counts-when-rewording-cited-source"
description: "When a compiled skill cites source lines, reword comments and docstrings keeping their line counts"
metadata:
  type: feedback
---

A compiled station skill cites source by line; rewording a comment or docstring that changes its line count moves every later citation. Keep the line count when rewording, or rebuild the skill.

**Why:** PRs #2400 and #2401 (2026-11-26).

**How to apply:** Diff `wc -l` of a cited file before and after a comment-only change.

**Source:** archive/.claude/memory/feedback/traps-met-renaming-and-then-removing-a-cli-spelling-2026-11.md item (3)

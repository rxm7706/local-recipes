---
name: "grep-tests-for-a-literal-before-renaming-it"
description: "Before renaming an entry point or rewording a message, grep the tests for the old literal"
metadata:
  type: feedback
---

Tests pin literals a name grep misses: station tests read entry-point names from pyproject.toml with tomllib (`groups[ENTRY_POINT_GROUP]['bmad-loop']`), and atlas's test_admission pins the word 'FastMCP' in a user-facing message. Grep the tests for the old literal, as a key and as text, before editing.

**Why:** PR #2396 and PR #2399 (2026-11-26).

**How to apply:** `git grep -n '<old literal>' -- '*/tests/*'` before the edit.

**Source:** archive/.claude/memory/feedback/traps-met-extending-one-declaration-across-five-stations-in.md item (6), archive/.claude/memory/feedback/traps-met-renaming-registration-names-across-four-packages-2.md item (2)

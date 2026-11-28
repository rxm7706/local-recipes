---
name: "run-same-named-test-modules-in-separate-pytest-calls"
description: "Run each station's same-named test module in its own pytest call; one call fails with 'import file mismatch'"
metadata:
  type: feedback
---

Running several stations' same-named test modules in one pytest call fails collection with 'import file mismatch'. Run each station's file in its own call.

**Why:** PR #2396 (2026-11-26).

**How to apply:** Loop over stations with one pytest call each.

**Source:** archive/.claude/memory/feedback/traps-met-extending-one-declaration-across-five-stations-in.md item (8)

---
name: "bind-station-exit-constants-with-a-meta-test"
description: "Keep station exit constants as integer literals and bind them to pyforge.core with a meta-test"
metadata:
  type: feedback
---

Each station's contract test reads its exit constants as integer literals (mason and steward by AST, scribe scans typer.Exit, atlas scans returns), so replacing a literal with a call into pyforge.core breaks that station's contract suite. Bind the shared values with a meta-test instead.

**Why:** PR #2396 (2026-11-26), one declaration across five stations.

**How to apply:** Leave the literal; add a test that compares it to the core constant.

**Source:** archive/.claude/memory/feedback/traps-met-extending-one-declaration-across-five-stations-in.md item (4)

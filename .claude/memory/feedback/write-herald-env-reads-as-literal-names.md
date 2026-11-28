---
name: "write-herald-env-reads-as-literal-names"
description: "Write herald env reads as literal names (envFlagOn('X')); a constant argument escapes the public-contract test"
metadata:
  type: feedback
---

Herald's contract test sees an environment read only as `process.env.X`, `process.env[CONST]` through an `export const`, an injected `env.X`, or a literal `envFlagOn('X')`. `envFlagOn(CONST)` escaped it: the test stayed green with the variable unlisted in contract.md.

**Why:** PR #2426 (2026-11-27).

**How to apply:** Write the literal name so the test forces the contract row.

**Source:** archive/.claude/memory/feedback/traps-met-making-herald-s-test-builds-keep-the-docs-pages-th.md item (5)

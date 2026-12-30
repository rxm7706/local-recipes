---
name: "after-a-planning-commit-re-run-docs-currency-and-scribe-s-sp"
description: "After a planning commit, rewrite unchanged capability lines and re-verify pages whose sources moved"
metadata:
  type: feedback
---

After a planning commit, re-run docs-currency and scribe's spec-not-behind-memlog test. A decision that leaves an initiative's capability line unchanged reds that test; a later correction does not clear it. Rewrite the capability line through bmad-agent-po so the ticket follows the memlog, and re-verify each authored page whose sources the commit moved.

Enforcement: detector — spec-not-behind-memlog and docs-currency

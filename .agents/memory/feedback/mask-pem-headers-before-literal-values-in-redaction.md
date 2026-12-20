---
name: "mask-pem-headers-before-literal-values-in-redaction"
description: "In redaction mask a PEM-header match to end of line before any literal mask of a resolved value"
metadata:
  type: feedback
---

In redaction, mask a PEM-header match to the end of its line before any literal mask of a resolved value: the literal mask hides the header the line-end mask keys on, and a JSON-escaped key body then leaks.

**Why:** PR #2425 (2026-11-27).

**How to apply:** Order redaction passes from structural to literal, with a test for a JSON-escaped key.

**Source:** archive/.claude/memory/feedback/traps-met-guarding-the-gitops-branch-before-any-cloud-run-20.md item (3)

---
name: "keep-measurement-instrumentation-cheap-and-restorable"
description: "Keep measurement instrumentation cheap, and copy a file before instrumenting it so you restore it before commit"
metadata:
  type: feedback
---

Instrumentation can cost more than the thing measured: hashing each build's fixture tree with rglob took herald's live half from 76 to 206 s. Copy the file before instrumenting it and restore from that copy before any commit.

**Why:** PR #2426 (2026-11-27).

**How to apply:** `cp <file> <scratch>/<file>.orig` before adding probes.

**Source:** archive/.claude/memory/feedback/traps-met-making-herald-s-test-builds-keep-the-docs-pages-th.md item (7)

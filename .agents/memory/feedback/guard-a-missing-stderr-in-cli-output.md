---
name: "guard-a-missing-stderr-in-cli-output"
description: "Guard sys.stderr is None and swallow OSError/ValueError; print(file=sys.stderr) lands on stdout when fd 2 is closed"
metadata:
  type: feedback
---

When fd 2 is closed at start-up `sys.stderr` is None and `print(..., file=sys.stderr)` writes to stdout, breaking a one-JSON-document stdout rule. Guard None and swallow OSError/ValueError, as warden's `_stderr` does.

**Why:** PRs #2400 and #2401 (2026-11-26).

**How to apply:** Route every diagnostic through one guarded helper.

**Source:** archive/.claude/memory/feedback/traps-met-renaming-and-then-removing-a-cli-spelling-2026-11.md item (2)

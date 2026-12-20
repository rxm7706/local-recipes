---
name: "background-long-runs-with-run-in-background"
description: "Start long runs with run_in_background, never with & inside a foreground Bash call"
metadata:
  type: feedback
---

A process started with `&` inside a foreground Bash call is not tracked, and no notice arrives when it ends. Start long runs with `run_in_background`, or wait for a stray one with a background `while kill -0 <pid>; do sleep 10; done`.

**Why:** PR #2434 (2026-11-27).

**How to apply:** Use the tool's background option for preflights and builds.

**Source:** archive/.claude/memory/feedback/traps-met-bringing-bmad-scripts-under-the-lint-gate-2026-11.md item (7)

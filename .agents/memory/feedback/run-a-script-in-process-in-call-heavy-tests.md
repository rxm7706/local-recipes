---
name: "run-a-script-in-process-in-call-heavy-tests"
description: "Run a script in-process in call-heavy tests, swapping cwd, env, argv, stdin and sys.path, with a subprocess parity test"
metadata:
  type: feedback
---

A test file that starts an interpreter per call (about 57 ms each) can run its script in-process: exec the compiled code in a fresh `__main__` module with the call's cwd, environment, argv, stdin and sys.path swapped in, map SystemExit to the exit code, and restore sys.modules after. Keep a parity test that holds each kind of result to a real subprocess's exit code, stdout and stderr.

**Why:** PR #2446 (2026-11-27).

**How to apply:** Move one test file at a time and keep the parity test.

**Source:** archive/.claude/memory/feedback/traps-met-building-the-remaining-test-and-ci-levers-in-one-c.md item (6)

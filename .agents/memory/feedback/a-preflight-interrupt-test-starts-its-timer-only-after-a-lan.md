---
name: "a-preflight-interrupt-test-starts-its-timer-only-after-a-lan"
description: "Start a preflight interrupt timer only after a lane is running and _on_sigint is installed"
metadata:
  type: feedback
---

A preflight interrupt test starts its timer only after a lane is running, when run_preflight has installed _on_sigint. Starting threading.Timer before run_preflight races the handler: under load the 0.3 s SIGINT lands on default_int_handler, pytest reports KeyboardInterrupt, and the scratch-root assertion never runs.

Enforcement: detector — src/shared/packages/pyforge-steward/tests/unit/test_preflight_scratch.py

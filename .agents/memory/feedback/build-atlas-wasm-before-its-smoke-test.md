---
name: "build-atlas-wasm-before-its-smoke-test"
description: "Run pyforge-atlas wasm/build.py before atlas's WASM smoke test; it skips until the build exists"
metadata:
  type: feedback
---

Atlas's WASM smoke test skips until `src/shared/packages/pyforge-atlas/wasm/build.py` has run; build first, then run it. It finds the headless shell when the full Chromium is absent.

**Why:** PR #2431 (2026-11-27).

**How to apply:** Read a skip in that test as 'not built', not as passing.


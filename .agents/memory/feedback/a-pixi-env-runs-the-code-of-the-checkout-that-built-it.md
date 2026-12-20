---
name: "a-pixi-env-runs-the-code-of-the-checkout-that-built-it"
description: "Run a worktree's pyforge checks from the worktree's own pixi env; another checkout's env imports that checkout's code"
metadata:
  type: feedback
---

The `pyforge-*` path packages install editable: an environment's site-packages holds a `.pth` file pointing at the `src/` of the checkout that installed it. Using another checkout's environment from a worktree therefore runs that checkout's station code, not the worktree's, and a check passes or fails on code the branch does not hold. That includes calling `<primary>/.pixi/envs/<env>/bin/python scripts/<x>.py` for a script that imports `pyforge`.

**Why:** in the 2026-10-08 to 2026-10-10 drains, checks of a just-landed main run through the primary checkout's environment tested the primary's older code. Re-checked 2026-12-02: the primary's pyforge-guild environment carries `_editable_impl_pyforge_doctor.pth`, whose path is the primary checkout's `src/shared/packages/pyforge-doctor/src`.

**How to apply:** in a worktree, run station checks through its own `pixi run -e <env> ...` (start the first install early; it takes minutes). Borrow another checkout's interpreter only for a script that imports no `pyforge` package, and say so when you report its verdict.

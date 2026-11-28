---
name: "write-pixi-lock-only-with-the-pixi-version-the-workspace-pin"
description: "Write pixi.lock only with the pixi version the workspace pins, and prove it in a clean clone"
metadata:
  type: feedback
---

Write pixi.lock only with the pixi version the workspace pins (requires-pixi and every workflow's pixi-version: 0.80.0 on 2026-11-18, 0.85.0 since PR #2415 on 2026-11-27; read requires-pixi, never this line), never with a newer local pixi. Why: on 2026-11-18 PR #2373's build, lint-types and Platform CI test jobs failed after a lock re-solved with a local pixi 0.84.2 was pushed: 0.84.2 records the unix virtual package per platform, and pixi 0.80.0 reads that as 'lock file not up-to-date with the workspace' within seconds, while every local lane, 'pixi lock --check' and a full pr-preflight passed on 0.84.2. Platform CI's two warden promotion-verdict tests also read warn instead of clean, because they shell to a plain 'pixi run -e pyforge-warden' that re-solves a lock CI considers stale. How to apply: 'pixi exec --spec pixi=<pinned> pixi lock', then prove it in a clean clone ('git clone --shared', then 'pixi exec --spec pixi=<pinned> pixi install -e <env> --locked'); when adding a tool that an older lock already carries in another environment (git 2.55.0), solve once with the version capped to the locked line and once more with the cap removed, so the solver does not take a newer build that moves unrelated pins. docs/how-to/run-and-read-pr-preflight.md carries the procedure.

Seen again: archive/.claude/memory/feedback/traps-met-holding-the-platform-to-one-pixi-one-python-and-on.md item (2) (2026-11-27, PR #2417): pixi lock re-solves a record only when the lock no longer satisfies its spec: lock once with the lagging package pinned in a feature, then once without the pin, and pixi keeps what it locked; target-version-check's message names this fix for the Python family.

Seen again: archive/.claude/memory/feedback/traps-met-declaring-the-estate-s-python-once-and-moving-pixi.md item (4) (2026-11-27, PR #2415).

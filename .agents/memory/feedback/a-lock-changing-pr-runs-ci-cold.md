---
name: "a-lock-changing-pr-runs-ci-cold"
description: "Never read a pixi.lock-changing PR's CI times as warm; every pixi cache key carries the lock hash"
metadata:
  type: feedback
---

Every setup-pixi cache key carries pixi.lock's hash, and pull requests write no cache, so a PR that changes the lock misses every pixi cache (Lint and types took 171 s against 88 s). A smaller environment's faster restore shows only after main writes its cache.

**Why:** PR #2405 (2026-11-26) and PR #2431 (2026-11-27).

**How to apply:** Measure a cache or environment-size change on the first PR after main has written its cache.

**Source:** archive/.claude/memory/feedback/traps-met-cutting-ci-s-checkout-and-pixi-setup-and-a-herald.md item (6), archive/.claude/memory/feedback/traps-met-cutting-the-preflight-and-ci-time-2026-11-26-branc.md item (10)

---
name: "story-246-2-review-fail-gitignore-ignores-pixi-lock-so-a-ste"
description: "A steward fixture pixi.lock is committed with a gitignore exception; the meta-test never falls back to the checkout lock"
metadata:
  type: feedback
---

Story 246.2 review FAIL: .gitignore ignores pixi.lock, so a steward cross-station fixture lock must be excepted like the warden fixtures and committed. The atlas lock meta-test reads that fixture lock and must not walk parents to the checkout lock.

Enforcement: prose — A steward fixture pixi.lock is committed with a gitignore exception; the meta-test never falls back to the checkout lock

---
name: "a-landing-can-leave-main-red-in-a-way-its-own-checks-did-not"
description: "After each landing, run detectors-ci on a fresh origin/main before pushing the next branch; a landing can red main"
metadata:
  type: feedback
---

A landing can leave main red in a way its own checks did not show: CI's detectors job is advisory, and each branch's preflight judged that branch, not main after the merge. After each landing, and before pushing the next branch, run the planning detectors on a fresh origin/main and fix a red there first.

**Why:** in the 2026-10-08 to 2026-10-10 drains, one marshal landing carried a bare `AD-14`, which `ad-citation-check` then failed in every later preflight, and another added a README that no bmad-drift rule classified. Each was found only by the next, unrelated push.

**How to apply:** in a worktree at origin/main, run `pixi run -e pyforge-guild detectors-ci` (or a full `PYFORGE_PREFLIGHT_SCOPE=full pixi run -e pyforge-guild pr-preflight`) from that worktree's own environment and read its exit code, not a piped tail. A red there is main's, not your branch's: fix it on its own branch before the next push.

Enforcement: prose — this record

---
name: "a-landing-can-leave-main-red-in-a-way-its-own-checks-did-not"
description: "After each landing, run detectors-ci on a fresh origin/main before pushing the next branch; a landing can red main"
metadata:
  type: feedback
---

A landing can leave main red in a way its own checks did not show: CI's detectors job is advisory, and each branch's preflight judged that branch, not main after the merge. After each landing, and before pushing the next branch, run the planning detectors on a fresh origin/main and fix a red there first.

**Why:** in the 2026-10-08 to 2026-10-10 drains, marshal 72.2 landed a spec with a bare `AD-14` in its review triage, and `ad-citation-check` then failed every later preflight; marshal 87.16 landed the preserve-manifests README (in the v6 store then; `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/preserve-manifests/README.md` now) with no bmad-drift classification rule. Each was found only by the next, unrelated push.

**How to apply:** in a worktree at origin/main, run `pixi run -e pyforge-guild detectors-ci` (or a full `PYFORGE_PREFLIGHT_SCOPE=full pixi run -e pyforge-guild pr-preflight`) from that worktree's own environment and read its exit code, not a piped tail. A red there is main's, not your branch's: fix it on its own branch before the next push.

Enforcement: prose — this record

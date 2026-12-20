---
name: "a-retro-cfe-minor-bump-of-the-conda-forge-expert-skill-trips"
description: "Carry marshal's drift re-sync in the change that makes a retro(cfe) MINOR bump; it trips bmad-drift surface-changed"
metadata:
  type: feedback
---

A `retro(cfe):` MINOR bump of the conda-forge-expert skill trips `bmad-drift`'s `surface-changed` warning (`skill_version: baseline X -> live Y`) by design, and it stays on `main` until marshal's living factory docs are re-synced. The change that makes the bump should carry the re-sync: per `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/SYNC-RUNBOOK.md`, a dated line on each living document the release touched (and on any whose banner states a figure it moved), `source_pin` on those, then commit, then `python scripts/bmad_drift_check.py --write-baseline` in a later commit so the baseline's `git_head` names the reconcile.

**Why:** 2026-12-06: PR #2520 cleared the warning (marshal Story 25.8); steward Story 100.15 merged an hour later with a MINOR bump to v8.109.0 and no re-sync, and the warning was back on `main` (cleared again by marshal Story 25.9, PR #2522). AGENTS.md says to run `bmad-drift-check` after a CFE retro; running it is not enough when it warns.

**How to apply:** After a retro(cfe) MINOR bump, run `pixi run -e pyforge-guild bmad-drift-check`; if it prints `surface-changed`, add the re-sync to the same PR (a marshal docs story under MARSHL-CAP-39) before pushing. Never stamp the baseline before the reconcile commit.

Enforcement: prose — this record

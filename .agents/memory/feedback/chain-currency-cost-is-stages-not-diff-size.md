---
name: "chain-currency-cost-is-stages-not-diff-size"
description: "Price a change that touches many stations by the chain stages it dates forward per station, not by its diff size"
metadata:
  type: feedback
---

Before committing to a change that touches several stations, count, per station, which chain-currency edges it will date forward (`research->brief`, `brief->prd`, `prd->arch`, `spec->prd`, `arch->epics`, `code->retro`, the `_FEEDS` pairs in `scripts/fleet_scan.py`) and what each forces: a re-read and dated reconciliation of every downstream artifact, or a real retro. A one-line edit repeated across stations can cost far more than its diff.

**Why:** on 2026-09-07 (marshal Epic 32) a one-line `requires-python` change per package produced about nine artifact reconciles and six retros; on 2026-09-27 (PR #1637) one CAP minted on each of mason and warden, whose PRD and spine were older than two days, turned `pr-preflight` red on `spec->prd`. A stamp without a genuine reconcile is forbidden (`_bmad-output/projects/pyforge-doctor/CHAIN-CURRENCY-RUNBOOK.md`), so the cheap way out does not exist.

**How to apply:** today's triggers are a memlog decision line or a new `research/` file (`a-memlog-event-line-that-begins-surface-reconcile-or-story-n`) and a package `pyproject.toml` edit (`a-pyproject-edit-needs-a-station-retro`). List the touched stations, read each one's PRD, spine and last retro dates, and budget each cascade in the same commit (the grace window is 2 days). Check with `pixi run -e pyforge-guild python scripts/chain_currency_sweep_check.py --project <slug> --json` before pushing.

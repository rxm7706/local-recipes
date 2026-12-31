---
type: epic
title: "Several preflights and worktrees share one machine (STEWRD-CAP-219)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-219]
sources: [docs/dreams/pyforge-steward.md]
companions: []
after: []
risk: medium
refined: false
updated: 2026-12-29
---

# Several preflights and worktrees share one machine (STEWRD-CAP-219)

## Description

Minted 2026-12-29 from the station Dream's entry of that date, "Planning and building run in parallel without constant merge conflicts". Phase 2 of the parallel-work effort. Each preflight sizes itself to every core, and parallel worktrees share ports, containers and Tier-3 storage.

## Outcome

Four full preflights run at once on one machine and all pass.

## Done when

- Four concurrent full preflights at --jobs 4 all pass.
- Two platform-ci-local runs proceed at the same time.
- A Tier-3 write in one worktree does not affect another worktree's checks.

## Boundaries

- Non-goal: Doctor's speed-budget calibration, which doctor Epic 95 carries.
- Non-goal: Marshal's fleet-wide dispatch cap, which marshal Epic 146 carries.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, STEWRD-CAP-219
- dream — docs/dreams/pyforge-steward.md, 2026-12-29
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/capabilities-pyforge-steward/capabilities-pyforge-steward.md, STEWRD-CAP-219

## Notes

- Decision: 2026-12-29 — STEWRD-CAP-219 declares the permanent flag `pyforge.steward.parallel_preflight`.
- Decision: 2026-12-29 — the operator asked for epics for every phase and detailed Stories only for the flag groundwork and Phase 1. This epic stays at epic level until its phase is taken up.
- Decision: 2026-12-29 — this epic waits on Epic 241 for the CI merge gate and the per-lane cache.
- Decision: 2026-12-31 — operator ruling: this epic waits on Epic 241 only for the CI merge gate. The per-lane cache is deferred with Story 241.5.

Planned scope, to be cut into Stories when the epic is refined:

- A machine-wide worker budget shared by every running preflight, with the detector runner sized from each run's share (D1, D3).
- Each platform-ci-local run gets its own ports, work directory and container names (D7).
- Each worktree gets its own Tier-3 folder, and selected outputs are published to the shared store explicitly (D9).
- CI concurrency is limited per pull request (D18).

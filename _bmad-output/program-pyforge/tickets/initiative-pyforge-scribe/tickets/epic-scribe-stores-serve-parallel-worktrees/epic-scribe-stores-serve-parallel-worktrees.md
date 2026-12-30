---
type: epic
title: "Scribe's stores serve parallel worktrees (SCRIBE-CAP-53)"
parent: initiative-pyforge-scribe
covers: [SCRIBE-CAP-53]
sources: [docs/dreams/pyforge-scribe.md, docs/dreams/pyforge-steward.md]
companions: []
after: []
risk: medium
refined: false
updated: 2026-12-29
---

# Scribe's stores serve parallel worktrees (SCRIBE-CAP-53)

## Description

Minted 2026-12-29 from the station Dream's entry of that date, "Scribe's instructions and stores follow parallel work". Phase 2 to 5 of the parallel-work effort. Parallel worktrees share one scribe test database, SKF anchors break when lines shift, and each memory capture edits a shared hub.

## Outcome

Parallel worktrees run scribe's suite, capture memory and recall without interfering.

## Done when

- Two concurrent scribe live suites pass.
- scribe capture writes only the new record.
- Recall in a fresh worktree returns cited results.

## Boundaries

- Non-goal: Editing the SKF block of AGENTS.md.
- Non-goal: Removing the rule of one agent per worktree.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md, SCRIBE-CAP-53
- dream — docs/dreams/pyforge-scribe.md, 2026-12-29
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/capabilities-pyforge-scribe/capabilities-pyforge-scribe.md, SCRIBE-CAP-53
- dream — docs/dreams/pyforge-steward.md, 2026-12-29

## Notes

- Decision: 2026-12-29 — SCRIBE-CAP-53 declares the permanent flag `pyforge.scribe.gate.bmad_estate`.
- Decision: 2026-12-29 — the operator asked for epics for every phase and detailed Stories only for the flag groundwork and Phase 1. This epic stays at epic level until its phase is taken up.
- Decision: 2026-12-29 — this epic waits on Epic 72 for the Phase 1 instruction updates.

Planned scope, to be cut into Stories when the epic is refined:

- Each test session gets its own database on the shared scribe Postgres server (D6).
- The BMAD estate catalog is rendered on demand and post-merge.
- SKF anchors are checked by symbol name, and re-anchoring runs post-merge (A23, B7).
- Memory hub listings are derived from the records, and stale paths in old records are advisory (A18).
- Harness projections come from one source (A24).
- Recall in a worktree with no graph falls back to the primary checkout's graph (D17).
- The serial-landing and serial-planning records are superseded, and the instructions follow Phases 2 to 5 (D2, D13, C11).
- Scribe's live-tree tests read the new record formats (C7).

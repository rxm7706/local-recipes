---
type: epic
title: "Scribe's stores serve parallel worktrees (SCRIBE-CAP-53)"
parent: initiative-pyforge-scribe
covers: [SCRIBE-CAP-53]
sources: [docs/dreams/pyforge-scribe.md, docs/dreams/pyforge-steward.md]
companions: []
after: []
risk: medium
refined: true
surface: ["src/shared/packages/pyforge-scribe/**", ".agents/memory/**", "scripts/harness_projection.py", "scripts/docs_bmad_estate.py", "scripts/bmad_estate_check.py", "AGENTS.md", "src/platform/config/flags.json", "src/platform/config/flag-overlays.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/.memlog.md", "scripts/.spec-surface-baseline.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/test-architecture.md"]
updated: 2026-12-31
---

# Scribe's stores serve parallel worktrees (SCRIBE-CAP-53)

## Description

Minted 2026-12-29 from the station Dream's entry of that date, "Scribe's instructions and stores follow parallel work". Phase 2 to 5 of the parallel-work effort. Parallel worktrees share one scribe test database, SKF anchors break when lines shift, and each memory capture edits a shared hub.

## Outcome

Parallel worktrees run scribe's suite, capture memory and recall without interfering.

## Requirements

- SCRIBE-CAP-53: Scribe shall let parallel worktrees use its database, memory records and recall without conflict.

## Story Coverage Matrix

| Story | Slice | Requirements covered |
| --- | --- | --- |
| 73.1 | memory hub listings are derived from the records | SCRIBE-CAP-53 |

## Done when

- scribe capture writes only the new record.
- Remaining Epic 73 Done when stays for Wave 5.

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
- Decision: 2026-12-31 — Story 73.1 is minted for Wave 4 step 2c. The remaining Epic 73 work stays for Wave 5.
- Decision: 2026-12-31 — Story 73.1 waits on Stories 72.1, 72.2 and 72.3. Those Stories are done.
- Decision: 2026-12-31 — Story 73.1 waits on doctor Stories 94.1 and 95.1. That wait is a Note, not an `after` id.

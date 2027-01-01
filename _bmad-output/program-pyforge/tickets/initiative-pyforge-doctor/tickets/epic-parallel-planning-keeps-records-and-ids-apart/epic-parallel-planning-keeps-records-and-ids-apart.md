---
type: epic
title: "Parallel planning keeps records and ids apart (DOCTOR-CAP-123)"
parent: initiative-pyforge-doctor
covers: [DOCTOR-CAP-123]
sources: [docs/dreams/pyforge-doctor.md, docs/dreams/pyforge-steward.md]
companions: []
after: []
risk: high
refined: true
surface: ["src/shared/packages/pyforge-doctor/**", "scripts/memlog.py", "scripts/detectors.py", "scripts/deferred_work_check.py", "src/platform/config/flags.json", "src/platform/config/flag-overlays.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/.memlog.md", "scripts/.spec-surface-baseline.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/test-architecture.md"]
updated: 2026-12-31
---

# Parallel planning keeps records and ids apart (DOCTOR-CAP-123)

## Description

Minted 2026-12-29 from the station Dream's entry of that date, "Doctor's checks judge each branch by what it changed". Phase 4 and 5 of the parallel-work effort. Two appends to one memlog or ledger conflict, parallel branches pick the same next id, and detectors can fail a branch for state it did not create.

## Outcome

Two branches plan on one station at once without conflicting records or colliding ids.

## Requirements

- DOCTOR-CAP-123: Doctor shall keep planning records apart and mint collision-resistant ids without contacting origin.

## Story Coverage Matrix

| Story | Slice | Requirements covered |
| --- | --- | --- |
| 95.1 | bookkeeping memlog entries go to per-Story files | DOCTOR-CAP-123 |

## Done when

- Two branches that append bookkeeping merge cleanly.
- Remaining Epic 95 Done when stays for Wave 5.

## Boundaries

- Non-goal: Editing _bmad/method/scripts/tickets.py.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md, DOCTOR-CAP-123
- dream — docs/dreams/pyforge-doctor.md, 2026-12-29
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/capabilities-pyforge-doctor/capabilities-pyforge-doctor.md, DOCTOR-CAP-123
- dream — docs/dreams/pyforge-steward.md, 2026-12-29

## Notes

- Decision: 2026-12-29 — DOCTOR-CAP-123 declares the permanent flag `pyforge.doctor.parallel_planning`.
- Decision: 2026-12-29 — the operator asked for epics for every phase and detailed Stories only for the flag groundwork and Phase 1. This epic stays at epic level until its phase is taken up.
- Decision: 2026-12-29 — this epic waits on Epic 94 for the narrowed docs checks and the post-merge fleet checks.
- Decision: 2026-12-30 — origin-ref id reservation is replaced by deterministic, collision-resistant ids. Leftover spec-surface stamp, sweep and reconcile scope is pruned.

Planned scope, to be cut into Stories when the epic is refined:

- Bookkeeping entries go to per-Story files that readers merge with the memlog, and the estate's memlog script stops restamping updated (A4, B9).
- Deferred-work rows are stored one file per row (A15).
- Two branches mint deterministic, collision-resistant capability, requirement, epic or Story ids without contacting origin (D12).
- A done epic reopens in the change that mints a fix-forward Story under it (D14).
- Expiries are reported in a scheduled job before they lapse (B14).
- Doctor's ticket-trace source uses marshal's ticket-store queue and cache, and doctor's live-tree tests read the new formats (D4, C7).
- ledger-direction reads merges up to the merge base with origin/main.
- ticket-trace and spec-lint judge only the tickets a branch changes, and id-mint-collision reads only open pull requests.
- The deferred_work_check.py wrapper and the follow-up half of deferred-work go.
- bmad-drift drops its classification failures.
- The speed budget and other timing tests run on a schedule.
- Decision: 2026-12-31 — Story 95.1 is minted for Wave 4 step 2b and waits on Story 94.1 alone. The remaining Epic 95 work stays for Wave 5.

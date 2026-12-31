---
type: epic
title: "Parallel planning keeps records and ids apart (DOCTOR-CAP-123)"
parent: initiative-pyforge-doctor
covers: [DOCTOR-CAP-123]
sources: [docs/dreams/pyforge-doctor.md, docs/dreams/pyforge-steward.md]
companions: []
after: []
risk: high
refined: false
updated: 2026-12-30
---

# Parallel planning keeps records and ids apart (DOCTOR-CAP-123)

## Description

Minted 2026-12-29 from the station Dream's entry of that date, "Doctor's checks judge each branch by what it changed". Phase 4 and 5 of the parallel-work effort. Two appends to one memlog or ledger conflict, parallel branches pick the same next id, and detectors can fail a branch for state it did not create.

## Outcome

Two branches plan on one station at once without conflicting records or colliding ids.

## Done when

- Two branches that mint ids without contacting origin receive different ids.
- Two branches deferring work on one station merge cleanly.
- A pull request that changes no planning file is unaffected by another branch's planning state.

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

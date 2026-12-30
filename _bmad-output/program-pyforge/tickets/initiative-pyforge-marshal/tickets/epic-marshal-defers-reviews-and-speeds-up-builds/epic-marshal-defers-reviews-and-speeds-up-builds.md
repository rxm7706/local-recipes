---
type: epic
title: "Marshal defers reviews and speeds up builds (MARSHL-CAP-320)"
parent: initiative-pyforge-marshal
covers: [MARSHL-CAP-320]
sources: [docs/dreams/pyforge-marshal.md, docs/dreams/pyforge-steward.md]
companions: []
after: []
risk: high
refined: false
updated: 2026-12-29
---

# Marshal defers reviews and speeds up builds (MARSHL-CAP-320)

## Description

Minted 2026-12-29 from the station Dream's entry of that date, "Marshal defers reviews and adopts the BMAD 7.3 speedups". Phase 2 and 5 of the parallel-work effort. Every dispatch runs the same review before merge, and BMAD 7.3's parallel and lighter paths go unused.

## Outcome

Low-risk work merges without waiting for review, and independent Stories build together.

## Done when

- A low-risk Story in deferred mode merges, and its result file records the pending review.
- A Story touching a protected surface is reviewed before merge.
- Each speedup's flag off restores the earlier behavior.

## Boundaries

- Non-goal: Editing vendored BMAD scripts by hand.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, MARSHL-CAP-320
- dream — docs/dreams/pyforge-marshal.md, 2026-12-29
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/capabilities-pyforge-marshal/capabilities-pyforge-marshal.md, MARSHL-CAP-320
- dream — docs/dreams/pyforge-steward.md, 2026-12-29

## Notes

- Decision: 2026-12-29 — MARSHL-CAP-320 declares the permanent flag `pyforge.marshal.review_modes`.
- Decision: 2026-12-29 — the operator asked for epics for every phase and detailed Stories only for the flag groundwork and Phase 1. This epic stays at epic level until its phase is taken up.
- Decision: 2026-12-29 — this epic waits on Epic 146 for parallel dispatch.
- Decision: 2026-12-29 — by the phase order of the steward Dream, this epic waits on doctor Epic 96. Its Stories carry the matching needs lines when they are cut.

Planned scope, to be cut into Stories when the epic is refined:

- pyforge.marshal.review_modes enables before-merge, deferred, batched and off. This amends D2, D14 and MARSHL-CAP-221.
- Deferred and batched reviews serve low-risk work and work whose flag is off.
- The pending review state sits on the Story's result file.
- A review is due at 48 hours, at 5 pending, or before the flag turns on, the capability ships or the epic closes, and due reviews run first.
- Protected surfaces always review before merge: security, secrets, hooks, CI permissions, merge gates, migrations, core contracts and high risk.
- Each BMAD 7.3 speedup is adopted behind its own flag: epic orchestration through ORCHESTRATE, shorter dependency chains and critical-path order, deferred and batched reviews, parallel per-station planning and batch refinement, risk-based review depth, scoped build verification, a light Story path, incremental re-review, review model routing, the `fast` mode of bmad-facilitate, a parallel TEA lens and archiving finished epics.

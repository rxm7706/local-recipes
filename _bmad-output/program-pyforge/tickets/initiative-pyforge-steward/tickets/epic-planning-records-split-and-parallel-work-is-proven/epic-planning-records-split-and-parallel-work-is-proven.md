---
type: epic
title: "Planning records split, and parallel work is proven (STEWRD-CAP-221)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-221]
sources: [docs/dreams/pyforge-steward.md]
companions: []
after: []
risk: high
refined: false
updated: 2026-12-29
---

# Planning records split, and parallel work is proven (STEWRD-CAP-221)

## Description

Minted 2026-12-29 from the station Dream's entry of that date, "Planning and building run in parallel without constant merge conflicts". Phase 4 to 6 of the parallel-work effort. Dream entries and capability-companion sections are appended to one file per station, and the session guards describe mechanisms this effort removes. This epic also closes the effort with its acceptance run.

## Outcome

Parallel mints on one station conflict only in files the sync command resolves, and the acceptance run shows the effort's goal met.

## Done when

- At least 90% of the conflicted paths of the 35 replayed merges merge cleanly, and the sync command resolves the rest except genuine code conflicts.
- Four branches, two on one station, each mint a capability and a Story, build and merge with no manual conflict resolution and at most one full preflight each.
- detectors-ci passes on main after every finalize.
- The conflict rate over the following weeks is recorded.

## Boundaries

- Non-goal: Rewriting the session guard set.
- Non-goal: Editing vendored BMAD scripts by hand.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, STEWRD-CAP-221
- dream — docs/dreams/pyforge-steward.md, 2026-12-29
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/capabilities-pyforge-steward/capabilities-pyforge-steward.md, STEWRD-CAP-221

## Notes

- Decision: 2026-12-29 — STEWRD-CAP-221 declares the permanent flag `pyforge.steward.split_planning_records`.
- Decision: 2026-12-29 — the operator asked for epics for every phase and detailed Stories only for the flag groundwork and Phase 1. This epic stays at epic level until its phase is taken up.
- Decision: 2026-12-29 — this epic waits on Epic 242 for parallel preflights.
- Decision: 2026-12-29 — this epic waits on Epic 243 for the derived registries.
- Decision: 2026-12-29 — this epic waits on Epic 246 for the narrowed gates.
- Decision: 2026-12-29 — this epic waits on Epic 247 for the post-merge workflow.
- Decision: 2026-12-29 — by the phase order of the steward Dream, this epic waits on doctor Epic 95, doctor Epic 97, marshal Epic 147, herald Epic 77, scribe Epic 73, mason Epic 54. Its Stories carry the matching needs lines when they are cut.

Planned scope, to be cut into Stories when the epic is refined:

- New Dream entries and capability-companion sections are stored as separate files (A12).
- The Product Owner's overrides take deterministic, collision-resistant ids that two branches mint without contacting origin, and reopen a done epic when a fix-forward Story joins it (D12, D13, D14).
- An upstream to-do asks that the memlog's updated field be optional (B9).
- A hook patch updates only the affected session-denial rows; the operator applies it (C11).
- Operator consent is batched, and standing rulings cover routine ledger modes (D16).
- The 35 historical conflicts are replayed, the four-branch trial runs, and conflicts are measured over the following weeks.

---
type: epic
title: "Every capability sits behind a flag (DOCTOR-CAP-125)"
parent: initiative-pyforge-doctor
covers: [DOCTOR-CAP-125]
sources: [docs/dreams/pyforge-doctor.md, docs/dreams/pyforge-steward.md, docs/dreams/feature-flag-governance.md]
companions: []
after: []
risk: medium
refined: false
updated: 2026-12-29
---

# Every capability sits behind a flag (DOCTOR-CAP-125)

## Description

Minted 2026-12-29 from the station Dream's entry of that date, "Doctor lays the flag groundwork and drops its stamping and sweep checks". Phase 3 to 5 of the parallel-work effort. Most live capabilities have no flag of their own, and the flag inventory joins flags to capabilities only through Stories.

## Outcome

Every live capability declares the flag that switches it.

## Done when

- The flag inventory lists a flag for every live capability.
- A newly minted capability with no flag is reported.

## Boundaries

- Non-goal: Rewriting the flags of products already built.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md, DOCTOR-CAP-125
- dream — docs/dreams/pyforge-doctor.md, 2026-12-29
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/capabilities-pyforge-doctor/capabilities-pyforge-doctor.md, DOCTOR-CAP-125
- dream — docs/dreams/pyforge-steward.md, 2026-12-29
- dream — docs/dreams/feature-flag-governance.md, 2026-12-29
- guild — _bmad-output/program-pyforge/tickets/initiative-pyforge-guild/initiative-pyforge-guild.md, FTFLAG-CAP-1

## Notes

- Decision: 2026-12-29 — DOCTOR-CAP-125 declares the permanent flag `pyforge.doctor.capability_flags`.
- Decision: 2026-12-29 — the operator asked for epics for every phase and detailed Stories only for the flag groundwork and Phase 1. This epic stays at epic level until its phase is taken up.
- Decision: 2026-12-29 — this epic waits on Epic 96 for the permanent flag class.

Planned scope, to be cut into Stories when the epic is refined:

- Every new capability declares a flag at mint time.
- Unflagged runtime and module capabilities are wired next.
- The rest are triaged per station.
- Finished one-time migrations retire.
- Product capabilities get flags of the estate's tree, since `standalone-product` retires for new Stories.
- The flag inventory is generated from the declared mapping.

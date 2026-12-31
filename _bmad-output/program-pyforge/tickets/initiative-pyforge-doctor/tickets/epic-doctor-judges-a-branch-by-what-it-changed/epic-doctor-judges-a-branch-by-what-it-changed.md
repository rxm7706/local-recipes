---
type: epic
title: "Doctor narrows its docs checks and runs fleet-wide checks after the merge (DOCTOR-CAP-122)"
parent: initiative-pyforge-doctor
covers: [DOCTOR-CAP-122]
sources: [docs/dreams/pyforge-doctor.md, docs/dreams/pyforge-steward.md]
companions: []
after: []
risk: high
refined: false
updated: 2026-12-30
---

# Doctor narrows its docs checks and runs fleet-wide checks after the merge (DOCTOR-CAP-122)

## Description

Minted 2026-12-29 from the station Dream's entry of that date, "Doctor's checks judge each branch by what it changed". Phase 3 of the parallel-work effort. Spec-surface stamping, the chain-currency sweep, line-numbered baselines and dated docs pages conflict or go stale whenever unrelated content moves.

## Outcome

Two branches that change different files under one Spec merge cleanly, and no stamp or sweep stands between them.

## Done when

- No spec-surface stamp or chain-currency sweep runs in detectors-ci.
- No baseline row stores a line number.
- A stale docs-currency date is a warning.

## Boundaries

- Non-goal: The roadmap, which herald Epic 77 carries.
- Non-goal: The test architecture, which marshal Epic 145 carries.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md, DOCTOR-CAP-122
- dream — docs/dreams/pyforge-doctor.md, 2026-12-29
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/capabilities-pyforge-doctor/capabilities-pyforge-doctor.md, DOCTOR-CAP-122
- dream — docs/dreams/pyforge-steward.md, 2026-12-29

## Notes

- Decision: 2026-12-29 — DOCTOR-CAP-122 declares the permanent flag `pyforge.doctor.narrowed_docs_checks`.
- Decision: 2026-12-29 — the operator asked for epics for every phase and detailed Stories only for the flag groundwork and Phase 1. This epic stays at epic level until its phase is taken up.
- Decision: 2026-12-29 — this epic waits on Epic 96 for the gate-flag reader.
- Decision: 2026-12-29 — by the phase order of the steward Dream, this epic waits on steward Epic 241. Its Stories carry the matching needs lines when they are cut.
- Decision: 2026-12-31 — operator ruling: this epic waits on steward Epic 241 only for the CI merge gate. Steward Story 241.5 is deferred out of Epic 241.
- Decision: 2026-12-30 — leftover spec-surface stamp, sweep and reconcile scope is pruned. Stamping and the chain-currency sweep still go. No remaining work writes a stamp or a reconcile record.

Planned scope, to be cut into Stories when the epic is refined:

- Spec-surface stamping is removed, and DOCTOR-CAP-88 retires. This supersedes card 10.
- The chain-currency sweep is removed, and DOCTOR-CAP-20 and DOCTOR-CAP-22 retire. This supersedes that part of card 13.
- dashboard-drift, check-layout, platform-policy-suite, general-docs-consistency, docs-shelf-occupancy, sibling-dreams-drift and mint_lint_check go.
- The capability-effect detector goes, and its module stays.
- Baselines anchor by content and split per station where they change often (A8, A9, B6).
- Docs-currency dates become warnings, and missing sources still fail.
- The page registry is read from each page's frontmatter and rendered at build time (A21).
- The generated docs pages render at the Pages build, and the flag inventory is a post-merge artifact (A3, B4, B17).
- Fleet and clock detectors run post-merge or on a schedule.

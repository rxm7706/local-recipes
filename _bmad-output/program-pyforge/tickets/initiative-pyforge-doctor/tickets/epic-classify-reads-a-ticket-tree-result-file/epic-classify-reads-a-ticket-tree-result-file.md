---
type: epic
title: "Classify reads a ticket-tree result file (DOCTOR-CAP-121)"
parent: initiative-pyforge-doctor
covers: [DOCTOR-CAP-121]
sources: [docs/dreams/pyforge-doctor.md]
companions: []
after: []
status: in-progress
risk: medium
refined: true
updated: 2026-12-29
surface: ["src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/factory.py", "src/shared/packages/pyforge-doctor/tests/unit/test_sources_factory.py", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/.memlog.md", "scripts/.spec-surface-baseline.json"]
---

# Classify reads a ticket-tree result file (DOCTOR-CAP-121)

## Description

Minted 2026-12-29 from the station Dream's entry of that date, "A ticket-tree Story result file is a run result". A v7.3.0 result file in the ticket tree currently classifies as a ticket.

## Outcome

Doctor's classify() returns tracked:run-result for a ticket-tree Story result file.

## Requirements

- DOCTOR-CAP-121: Doctor shall class a ticket-tree Story result file as a run result.

## Done when

- Story 93.1 is done, and DOCTOR-CAP-121 holds.

## Boundaries

- Non-goal: editing `_bmad/method/scripts/tickets.py`.
- Non-goal: moving the knowledge packs.
- Non-goal: starting governed-analytics.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md
- dream — docs/dreams/pyforge-doctor.md, 2026-12-29

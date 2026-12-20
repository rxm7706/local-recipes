---
type: epic
title: "Stations tell each other things"
parent: initiative-pyforge-steward
covers: [STEWRD-REQ-17, STEWRD-REQ-18, STEWRD-REQ-19, STEWRD-REQ-20, UNIFY-CAP-10, UNIFY-CAP-8]
sources: []
companions: []
after: []
status: done
risk: low
---

# Stations tell each other things

## Description

Events ride redis-broker from Story 20.2. This epic does not re-split Redis.

## Outcome

Events ride redis-broker from Story 20.2.

## Requirements

- STEWRD-REQ-17 (FR-17): Ceiling display ← STEWRD-CAP-4
- STEWRD-REQ-18 (FR-18): Manual check (honest stub) ← STEWRD-CAP-4
- STEWRD-REQ-19 (FR-19): One-command module provisioning ← STEWRD-CAP-18
- STEWRD-REQ-20 (FR-20): Module discovery ← STEWRD-CAP-19
- UNIFY-CAP-10: The platform shall contain failure: failing dependencies degrade callers, concurrent writers cannot corrupt shared state, validation errors reach users inline, restarts reconcile without duplicating.
- UNIFY-CAP-8: A durable event backbone shall carry structured events between stations, with consumer groups, poison-message quarantine and a ceiling on cascade depth.

## Done when

- Every story of this epic is done and requirements STEWRD-REQ-17, STEWRD-REQ-18, STEWRD-REQ-19, STEWRD-REQ-20 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 24` (ledger key `epic-24`: done).

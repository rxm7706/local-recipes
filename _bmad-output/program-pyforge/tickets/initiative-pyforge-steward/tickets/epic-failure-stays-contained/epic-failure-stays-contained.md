---
type: epic
title: "Failure stays contained"
parent: initiative-pyforge-steward
covers: [STEWRD-REQ-26, STEWRD-REQ-27, STEWRD-REQ-28, STEWRD-REQ-29, UNIFY-CAP-10]
sources: []
companions: []
after: []
status: done
risk: low
---

# Failure stays contained

## Description

Each invariant has a test that fails with the mechanism absent (canopy:AD-15).

## Outcome

Each invariant has a test that fails with the mechanism absent (canopy:AD-15).

## Requirements

- STEWRD-REQ-26 (FR-26): The image proves itself at build time ← STEWRD-CAP-131
- STEWRD-REQ-27 (FR-27): Bidirectional propagation ← STEWRD-CAP-57
- STEWRD-REQ-28 (FR-28): Zero-loop guarantee ← STEWRD-CAP-58
- STEWRD-REQ-29 (FR-29): Idempotent update processing ← STEWRD-CAP-59
- UNIFY-CAP-10: The platform shall contain failure: failing dependencies degrade callers, concurrent writers cannot corrupt shared state, validation errors reach users inline, restarts reconcile without duplicating.

## Done when

- Every story of this epic is done and requirements STEWRD-REQ-26, STEWRD-REQ-27, STEWRD-REQ-28, STEWRD-REQ-29 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 25` (ledger key `epic-25`: done).

---
type: epic
title: "Teardown, the front door and the required-check read fail closed (spec-pyforge-marshal:CAP-287, CAP-304, CAP-210)"
parent: initiative-pyforge-marshal
covers: [MARSHL-CAP-210, MARSHL-CAP-287, MARSHL-CAP-304]
sources: []
companions: []
after: []
status: done
risk: low
---

# Teardown, the front door and the required-check read fail closed (spec-pyforge-marshal:MARSHL-CAP-287, MARSHL-CAP-304, MARSHL-CAP-210)

## Description

Minted 2026-11-25 from the station Dream's entry of the same date on the operator ruling of 2026-11-25: "can we close and complete these too - * DW-doctor-61-1-1: four governance Specs need a re-derive on your render route. * The lower-severity code defects from the review, as open deferred-work rows on eight stations' ledgers." The review of main `7da08791f3` left three marshal defects below high severity as the open row `DW-marshal-review-2026-11-24-1`.
**HARD boundaries:**
- Each defect is reproduced by a failing test before its code changes; one the tree does not reproduce is recorded as not a defect and its code is left alone.
- The frozen exit domain gains no code and `contract.md` does not move.
- No flag is added, and the preserve scan stays behind the flag it already has.

## Outcome

Minted 2026-11-25 from the station Dream's entry of the same date on the operator ruling of 2026-11-25: "can we close and complete these too - * DW-doctor-61-1-1: four governance Specs need a re-derive on your render route.

## Requirements

- MARSHL-CAP-210: refusal semantics, mirroring teardown
- MARSHL-CAP-287: preserved work is an annotated tag, and nothing removes a working copy it does not hold
- MARSHL-CAP-304: marshal's public contract is one companion, and a meta-test keeps it complete

## Done when

- Every story of this epic is done and requirements MARSHL-CAP-210, MARSHL-CAP-287, MARSHL-CAP-304 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 121` (ledger key `epic-121`: done).

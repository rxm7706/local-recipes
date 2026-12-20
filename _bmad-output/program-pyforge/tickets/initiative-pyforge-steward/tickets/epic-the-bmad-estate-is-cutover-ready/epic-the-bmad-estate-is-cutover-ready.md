---
type: epic
title: "The BMAD estate is cutover-ready (spec-bmad-suite-lifecycle CAP-9)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-38]
sources: []
companions: []
after: []
status: done
risk: low
---

# The BMAD estate is cutover-ready (spec-bmad-suite-lifecycle CAP-9)

## Description

**Spec binding.** Decomposes `spec-bmad-suite-lifecycle` CAP-9 (companion `cutover-readiness.md`:
prerequisites P1–P17, gaps G1–G11; PRD FR-9; spine AD-7, AD-8 and the inherited `fnd:AD-5`,
`fnd:AD-12`, `fnd:AD-20`). **HARD boundaries:** the cutover Spec is evergreen and never re-derived —
this epic writes memlog relays and readiness artifacts, never Epic 44 stories; Story 44.3 is not
flipped while any P line is red (AD-8); the mechanisms stay with their owners (14.8 re-applies
customizations, marshal 30.2/30.5 retire rulebooks and shims, doctor 20.2/20.3 build the
detectors) — this epic proves and relays (AD-7).

## Outcome

Spec binding.

## Requirements

- STEWRD-CAP-38: BMAD-estate cutover readiness

## Done when

- Every story of this epic is done and requirements STEWRD-CAP-38 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 47` (ledger key `epic-47`: done).

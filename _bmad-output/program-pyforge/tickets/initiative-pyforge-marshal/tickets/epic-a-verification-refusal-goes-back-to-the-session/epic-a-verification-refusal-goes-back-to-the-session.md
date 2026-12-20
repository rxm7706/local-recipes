---
type: epic
title: "A verification refusal goes back to the session that wrote the change (spec-pyforge-marshal CAP-286)"
parent: initiative-pyforge-marshal
covers: [MARSHL-CAP-286, MARSHL-REQ-233]
sources: []
companions: []
after: []
status: done
risk: low
---

# A verification refusal goes back to the session that wrote the change (spec-pyforge-marshal MARSHL-CAP-286)

## Description

Minted 2026-10-03 from the station Dream's entry of that date (evening), at the operator's request after the verification
cost analysis: refusals were redone as whole sessions or fixed by hand. A new epic because MARSHL-CAP-286 is new behaviour.
**HARD boundaries:** one fix turn per refusal; verification is never relaxed; flagged (`pyforge.marshal.verify_fix_loop`,
OFF in production); the resume form is profile data (AD-19).

## Outcome

Minted 2026-10-03 from the station Dream's entry of that date (evening), at the operator's request after the verification cost analysis: refusals were redone as whole sessions or fixed by hand.

## Requirements

- MARSHL-CAP-286: a verification refusal goes back to the session that wrote the change for one fix turn
- MARSHL-REQ-233 (FR-233): Dispatch shall send a verification refusal back to the session that wrote the change for one fix turn, behind `pyforge.marshal.verify_fix_loop` ← MARSHL-CAP-286

## Done when

- Every story of this epic is done and requirements MARSHL-CAP-286 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 85` (ledger key `epic-85`: done).

---
type: epic
title: "The estate verify after a refresh reads true (spec-pyforge-steward CAP-167)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-167]
sources: []
companions: []
after: []
status: done
risk: low
---

# The estate verify after a refresh reads true (spec-pyforge-steward STEWRD-CAP-167)

## Description

Minted 2026-12-04 from the station Dream's entry of the same date ("The estate verify after a refresh reads true"). The operator's `estate verify` after the 2026-12-04 refresh (PR #2491) went red on the Guild bound and on five rows that the full `pr-preflight` showed green, and the operator ruled "Merge, file follow-up". Four of the five rows came from the verify's harness or from tests that depended on xdist grouping. The fifth, the codegraph probe, is expected.
**HARD boundaries:**
- No capability text of `spec-pyforge-steward` moves, and no pin moves without an operator ruling.
- The Guild bound and the pytest hold are the operator's decisions. They wait for a ruling, and the bound becomes Story 161.2.
- No flag (a chore).

## Outcome

Minted 2026-12-04 from the station Dream's entry of the same date ("The estate verify after a refresh reads true").

## Requirements

- STEWRD-CAP-167: the estate's library and BMAD pins move on one policy-driven, measured, repeatable path

## Done when

- Every story of this epic is done and requirements STEWRD-CAP-167 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 161` (ledger key `epic-161`: done).

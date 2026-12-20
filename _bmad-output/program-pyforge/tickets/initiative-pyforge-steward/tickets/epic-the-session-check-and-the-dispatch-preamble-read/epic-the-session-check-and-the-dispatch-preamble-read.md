---
type: epic
title: "The session check and the dispatch preamble read each other's real output"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-5]
sources: []
companions: []
after: []
status: done
risk: low
---

# The session check and the dispatch preamble read each other's real output

## Description

Minted 2026-10-01 from the station Dream's entry of the same date, found while dispatching Story 78.1. The steward
half (the session check reads marshal's seed envelope) is Story 73.1, STEWRD-CAP-162; this epic is the other half, a defect
in Story 63.4's dispatch wiring (STEWRD-CAP-5), so no CAP is minted. A new epic because Epic 63 is `done`. **HARD
boundaries:** marshal calls the steward CLI and never imports `pyforge.steward`; steward's stream convention for a
failed duty's report (stderr) does not change; AC5's strictness stays.

## Outcome

Minted 2026-10-01 from the station Dream's entry of the same date, found while dispatching Story 78.1.

## Requirements

- STEWRD-CAP-5: `pyforge-guild`: one minimal environment is the default for every agent and harness

## Done when

- Every story of this epic is done and requirements STEWRD-CAP-5 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 79` (ledger key `epic-79`: done).

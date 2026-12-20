---
type: epic
title: "Every harness's model list refreshes from its own live source (spec-pyforge-marshal CAP-285)"
parent: initiative-pyforge-marshal
covers: [MARSHL-CAP-285, MARSHL-REQ-232]
sources: []
companions: []
after: []
status: done
risk: low
---

# Every harness's model list refreshes from its own live source (spec-pyforge-marshal MARSHL-CAP-285)

## Description

Minted 2026-10-02 from the station Dream's entry of the same date (night, later), at the operator's request to refresh
the model lists for Claude, Cursor, Gemini and Copilot from their live sources. A new epic because the token-economy
epics are `done`. **HARD boundaries:** operator-run only, never during dispatch or policy load; the source is profile
data (AD-19); no LLM client and no model call; the price catalog keeps only priced models; the report is advisory.

## Outcome

Minted 2026-10-02 from the station Dream's entry of the same date (night, later), at the operator's request to refresh the model lists for Claude, Cursor, Gemini and Copilot from their live sources.

## Requirements

- MARSHL-CAP-285: an operator-run refresh reads every harness's live model list and reports drift
- MARSHL-REQ-232 (FR-232): Marshal shall read every harness's live model list in an operator-run refresh and report drift ← MARSHL-CAP-285

## Done when

- Every story of this epic is done and requirements MARSHL-CAP-285 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 84` (ledger key `epic-84`: done).

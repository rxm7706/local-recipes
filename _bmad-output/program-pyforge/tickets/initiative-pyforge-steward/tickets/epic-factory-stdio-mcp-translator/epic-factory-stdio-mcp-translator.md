---
type: epic
title: "Factory stdio MCP translator (spec-mcp-factory-stdio-translator)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-71, STEWRD-CAP-72]
sources: []
companions: []
after: []
status: done
risk: low
---

# Factory stdio MCP translator (spec-mcp-factory-stdio-translator)

## Description

**Retroactive.** Slice 1 (the CRC gunicorn sidecar bridge) shipped `#858`; the operator
scheduled slice 2 the same day, 2026-08-26, and it shipped `ba4ae74f73` within that
session — but no story was ever written for it, so `chain-completeness` flagged the
Spec as undecomposed despite the code being real, tested, and running. This epic
documents what already exists; no new implementation.

## Outcome

Retroactive.

## Requirements

- STEWRD-CAP-71: stdio wrap of a FastMCP 3 child
- STEWRD-CAP-72: explicit non-CRC claim

## Done when

- Every story of this epic is done and requirements STEWRD-CAP-71, STEWRD-CAP-72 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 38` (ledger key `epic-38`: done).

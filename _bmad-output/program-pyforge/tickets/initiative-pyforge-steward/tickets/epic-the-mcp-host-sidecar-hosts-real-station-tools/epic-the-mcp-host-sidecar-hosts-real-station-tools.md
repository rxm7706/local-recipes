---
type: epic
title: "The mcp-host sidecar hosts real station tools (spec-mcp-host-real-station-tools)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-73, STEWRD-CAP-74, STEWRD-CAP-75]
sources: []
companions: []
after: []
status: done
risk: low
---

# The mcp-host sidecar hosts real station tools (spec-mcp-host-real-station-tools)

## Description

**Retroactive.** All three CAPs shipped `20a85dcc79` (2026-09-12, "mcp-host sidecar
hosts marshal's real MCP tools") and each carries its own dated `shipped:` proof
line in the Spec, but no story was ever written, so `chain-completeness`'s new
delivered-Spec arm flagged the Spec as undecomposed despite the code being real,
deployed, and proven live on CRC. This epic documents what already exists; no new
implementation. Additive to `spec-mcp-era-isolation`'s shipped slices 1-3, which
are held exactly as they were.

## Outcome

Retroactive.

## Requirements

- STEWRD-CAP-73: the deployed `/stations/<name>/mcp` reaches the station's real tool
- STEWRD-CAP-74: a station without a real app keeps its identity stub
- STEWRD-CAP-75: the deployed proof

## Done when

- Every story of this epic is done and requirements STEWRD-CAP-73, STEWRD-CAP-74, STEWRD-CAP-75 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 58` (ledger key `epic-58`: done).

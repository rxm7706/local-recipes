---
type: epic
title: "Cluster requires mcp-host (spec-mcp-era-isolation CAP-4)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-70]
sources: []
companions: []
after: []
status: done
risk: low
---

# Cluster requires mcp-host (spec-mcp-era-isolation CAP-4)

## Description

Slice 1 shipped the bridge. This epic fail-louds the **cluster** overlay so
mcp-host cannot be omitted. Not STEWRD-CAP-19. Not slice 3. First query-plane dispatch
stays 34.1; this story is serial after that session (no code dep).

## Outcome

Slice 1 shipped the bridge.

## Requirements

- STEWRD-CAP-70: cluster overlay cannot omit mcp-host

## Done when

- Every story of this epic is done and requirements STEWRD-CAP-70 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 35` (ledger key `epic-35`: done).

---
type: epic
title: "Marshal's own MCP server starts, and preflight proves it"
parent: initiative-pyforge-marshal
covers: [MARSHL-CAP-1, MARSHL-CAP-21, MARSHL-CAP-22, MARSHL-REQ-175, MARSHL-REQ-176, MARSHL-REQ-5]
sources: []
companions: []
after: []
status: done
risk: low
---

# Marshal's own MCP server starts, and preflight proves it

## Description

Minted 2026-10-25 from the station Dream's entry of the same date (marshal's own MCP server has never started), at the
operator's ruling "Go with the migration: move marshal-mcp to the official SDK MCPServer, add a real --help, and make
preflight run a startup handshake. Plan it as one marshal story through the full Dream-to-code chain." `marshal-mcp`
builds its server on the third-party `fastmcp` package, which no environment that has `marshal-mcp` installs, so every
start has exited 1 since Story 18.1. The preflight probe (`MRS-PREFLIGHT-012`) checks only that the command is on
`PATH`, so it reports the server healthy. A fix under MARSHL-CAP-1, MARSHL-CAP-21 and MARSHL-CAP-22, so no CAP is minted and no flag is
added. It is a new epic because Epics 6 and 18 are done.
**HARD boundaries:**
- The registered tools keep their names, arguments and delegation to `tools.py`; only the SDK class changes.
- The probe imports no MCP SDK, never reads or writes `~/.claude.json` (AD-43), and always stops the server it starts with its whole process group.
- No package new to the factory: `pyforge-guild` already carries the `mcp` SDK; it is declared, and the
  `pyforge-marshal` test env gains it.

## Outcome

Minted 2026-10-25 from the station Dream's entry of the same date (marshal's own MCP server has never started), at the operator's ruling "Go with the migration: move marshal-mcp to the official SDK MCPServer, add a real --help, and make preflight run a startup handshake.

## Requirements

- MARSHL-CAP-1: loop homes and isolation
- MARSHL-CAP-21: Marshal shall let an agent reach any craft through a named, typed tool
- MARSHL-CAP-22: Marshal shall give a fresh checkout working tools without hand-editing a machine-global file
- MARSHL-REQ-175 (FR-153): Marshal shall expose capabilities as named tools with typed arguments and structured answers ← MARSHL-CAP-21
- MARSHL-REQ-176 (FR-154): Marshal shall register its tool surface per home through the rendered `marshal init` `.mcp.json`, so the surface survives a clone ← MARSHL-CAP-22
- MARSHL-REQ-5 (FR-5): Marshal shall verify at initialization that the run can start ← MARSHL-CAP-1

## Done when

- Every story of this epic is done and requirements MARSHL-CAP-1 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 103` (ledger key `epic-103`: done).

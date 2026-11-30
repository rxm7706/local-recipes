---
name: "operator-ruling-d29-of-2026-11-29-harness-parity-and-burn-do"
description: "D29: Cursor's tracked MCP config lists conda_forge_server in full once its submission denial is live-verified"
metadata:
  type: project
---

Operator ruling D29 of 2026-11-29 (harness-parity and burn-down gates; the Tier-3 gap analysis HARNESS-PARITY-GAP-ANALYSIS.md section 1): Story 156.5 live-verifies that a Cursor session's conda_forge_server submission call is denied by the hook and records it in the Cursor profile's evidence; D10 is then met for Cursor, so the tracked .cursor/mcp.json lists conda_forge_server with its full tool set and repo-relative paths; no change to conda_forge_server.py.

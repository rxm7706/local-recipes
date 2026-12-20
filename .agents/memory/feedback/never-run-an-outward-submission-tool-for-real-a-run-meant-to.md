---
name: "never-run-an-outward-submission-tool-for-real-a-run-meant-to"
description: "Never run an outward submission tool for real, even in a run meant to fail; use its dry form or hand over the call"
metadata:
  type: feedback
---

Never run an outward submission tool for real, a run meant to fail included: a red run still submits. Pass the tool's dry form (dry_run true for the MCP tools, no --yes for the mason verbs) and hand the operator the real call.

**Why:** the MCP submission tools take dry_run false unless told, so a call made only to watch a test or a check fail still submits; steward Story 168.1's review of 2026-12-19 found the shell client a live route to that call.

**How to apply:** put the line in every brief that could reach a submission tool. The roster rows outward-package-submission and outward-mcp-submission in docs/governance/guild-roster.json name each tool and its sanctioned dry form; migrate_to_v1 has none, so hand the operator that call.

Enforcement: hook — outward-package-submission, outward-mcp-submission

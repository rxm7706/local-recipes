---
type: epic
title: "The atlas CLI reaches the verbs its contracts name, from any directory (fix under spec-pyforge-atlas CAP-9)"
parent: initiative-pyforge-atlas
covers: [ATLAS-CAP-9, ATLAS-CAP-74, ATLAS-REQ-83]
sources: []
companions: []
after: []
status: done
risk: low
---

# The atlas CLI reaches the verbs its contracts name, from any directory (fix under spec-pyforge-atlas ATLAS-CAP-9)

## Description

Minted 2026-10-18 from the station Dream's entry of that date (the atlas CLI has no verbs). The operator ran the skill's
quick-start command, `pyforge atlas run --pipeline core`, from the repo root on 2026-10-17; it exited 2 with `Got
unexpected extra argument (run)`. `pyforge.atlas.__main__.main` hands every argument to Kedro's `find_run_command`,
which returns the `run` command itself, so the binary reaches no verb at all, while the skill, the `bmad-agent-atlas`
persona, the FR-155 parity gate (`mcp/parity.py`, which reads `kedro.framework.cli.project.project_group`) and
`TOOL_SPECS` (`["run", "--pipeline", <name>]`) all name verbs. From the repo root a run also reads the repo root's own
`conf/`, not atlas's catalog, because Kedro's project discovery starts at the cwd. A defect against `spec-pyforge-atlas`
ATLAS-CAP-9 (agents trigger and read the pipeline natively), so no CAP is minted; a new epic because the epics that shipped
the CLI (2, Story A1; its `--version` intercept came from steward Story 7.1), the skill (18) and the gate (24) are done. **HARD boundaries:**
- The binary dispatches to Kedro's own `project_group`, the group the parity gate already reads; Kedro's routing is
  not reimplemented and no plugin or global command is added to the surface.
- The project root is the one the MCP face pins (`mcp/session.py` `PROJECT_ROOT`); `--version` stays the
  first-token-only intercept that loads no Kedro.
- No pipeline, dataset, catalog entry or MCP tool behaviour changes; `TOOL_SPECS` changes only its declared CLI argv
  (`--pipeline` to `--pipelines`, Kedro 1.6's non-deprecated flag).

## Outcome

Minted 2026-10-18 from the station Dream's entry of that date (the atlas CLI has no verbs).

## Requirements

- ATLAS-CAP-9: agents trigger and read the pipeline natively

## Done when

- Every story of this epic is done and requirements ATLAS-CAP-9 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/initiative-pyforge-atlas.md, section Requirements

## Notes

- Converted from v6 `## Epic 33` (ledger key `epic-33`: done).

## Validation — 2026-12-27

Read against the architecture's currency reconciliation of 2026-12-27 with `tickets.py status`: Epic 33's three Stories are
`done` and the tree reports no problem. Story 33.3 builds ATLAS-CAP-74 and ATLAS-REQ-83, so the epic covers them as well (the
initiative's `.memlog.md` decision of that date); the retrospective sits beside this file.

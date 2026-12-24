---
id: 2
type: story
title: "the upstream to-do list and the library catalog say what would not move"
parent: epic-atlas-environments-lock-newest-kedro-and-vizro
covers: [STEWRD-CAP-167]
after: [1]
refined: false
hitl: false
risk: low
flag-exempt: docs-only   # the upstream to-do list, the library catalog and one comment
---

# the upstream to-do list and the library catalog say what would not move

## Description

The upstream to-do list gains two items: `dagster` stays at 1.13.28 while its command-line packages require `typer` below 0.26, and `kedro-mcp` 0.1.2 does not import beside `fastmcp` 4. The comment beside `kedro-mcp` in `pixi.toml` and the library catalog say what was measured, and the catalog names the versions the lock holds.

## Requirements

Verify: `upstream-todos-check` exits 0 with both items in the list, each with `state` `proposed`, `fix_kind` `source` and evidence that names the packages, the versions and the date read; `llms-full-check` exits 0; the catalog's lines for `kedro-mcp`, `kedro-skills` and `dagster` say what is installed and what does not work; once `main` holds the four knowledge bases under `.claude/docs/`, their lines on what atlas's environment resolves name the locked versions

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-atlas-environments-lock-newest-kedro-and-vizro/epic-atlas-environments-lock-newest-kedro-and-vizro.md

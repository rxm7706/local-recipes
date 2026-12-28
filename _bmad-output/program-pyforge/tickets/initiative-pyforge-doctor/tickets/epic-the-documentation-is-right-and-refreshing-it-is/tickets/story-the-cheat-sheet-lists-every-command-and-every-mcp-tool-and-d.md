---
id: 7
type: story
title: "The cheat sheet lists every command and every MCP tool, and doctor's kill switch takes --format and --json"
parent: epic-the-documentation-is-right-and-refreshing-it-is
covers: [DOCTOR-CAP-84]
after: []
hitl: false
risk: low
flag-exempt: detector-or-gate   # not gated: an added output option on an existing command, its text unchanged, and a generated docs page; a flag would make either exist on some machines only
---

# The cheat sheet lists every command and every MCP tool, and doctor's kill switch takes --format and --json

## Description

`scripts/docs_station_cli.py` lists, for each station's console scripts, every command below the script (its help line and long options) from `pyforge.core.cli_tree`, walked in a fresh child process, before the top-level `--help`; then an MCP section read from source without starting a server: each platform-host station face and its tools with their one-line descriptions, the command each face's start tool runs from `STATION_VERBS`, which faces the mcp-host sidecar serves for real, and the stdio servers (`marshal-mcp` and the one MCP manifest's). `doctor flags kill-switch` gains `--json`, and doctor's `align_json_options` call gives it `--format json`: one object of what its result line prints, a refusal as one JSON line on stderr, its text unchanged; its row leaves the known-gaps list, which is then empty.

## Requirements

Verify: a generator test per part (every walked command is a row; an unwalkable script is a note; each tool form is read: a decorated function, a name constant, an imported constant, a start/get pair, an imported builder); a live-tree test names the 11 servers and their 92 tools; the page regenerates and `docs-currency` passes; with --json the kill switch prints one object whose keys are named and a refusal is one JSON line, and with neither flag its text is byte-identical; the known-gaps list is empty and the guild output check passes

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-the-documentation-is-right-and-refreshing-it-is/epic-the-documentation-is-right-and-refreshing-it-is.md

## Notes

- from: operator ruling of 2026-12-27 (the cheat sheet without every command is not helpful); the doctor Dream's entry of 2026-12-28; steward Dream 2026-12-28 (doctor's one command goes with Story 30.7)

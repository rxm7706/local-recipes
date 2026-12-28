---
id: 7
type: story
title: "Scribe's nine commands take --format and --json"
parent: epic-one-command-grammar
covers: [UNIFY-CAP-5]
after: [5]
hitl: false
risk: low
flag-exempt: detector-or-gate   # not gated: an added output option on existing commands, their text unchanged; a flag would make it exist on some machines only
---

# Scribe's nine commands take --format and --json

## Description

`scribe capture`, `catalog bmad-estate`, `graph compile`, `index build`, `index move-list`, `index refresh`, `index report`, `promotion-lag` and `recall` each declare `--format text|json` and `--json` (scribe is a typer CLI, so both are declared). The JSON is the data the text prints, as one object; the text stays byte-identical. Scribe's nine rows leave the known-gaps list.

## Requirements

Verify: a test per converted command: with --json its output parses as one object whose keys are named, and with neither flag its text is byte-identical to before; the station's rows are gone from the known-gaps list and the guild output check passes

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-one-command-grammar/epic-one-command-grammar.md

## Notes

- from: operator rulings of 2026-12-27 and 2026-12-28; the steward Dream's entry of 2026-12-28 (four conversion Stories)

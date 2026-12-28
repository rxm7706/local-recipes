---
id: 6
type: story
title: "Marshal's five remaining commands take --format and --json"
parent: epic-one-command-grammar
covers: [UNIFY-CAP-5]
after: [5]
hitl: false
risk: low
flag-exempt: detector-or-gate   # not gated: an added output option on existing commands, their text unchanged; a flag would make it exist on some machines only
---

# Marshal's five remaining commands take --format and --json

## Description

`marshal factory checkpoint`, `factory challenge resolve`, `preserve tag`, `preserve push` and `preserve retire` each gain `--format text|json`; marshal's `align_json_options` call gives `--json`. The JSON is the data the text prints, as one object; the text stays byte-identical. Marshal's five rows leave the known-gaps list.

## Requirements

Verify: a test per converted command: with --json its output parses as one object whose keys are named, and with neither flag its text is byte-identical to before; the station's rows are gone from the known-gaps list and the guild output check passes

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-one-command-grammar/epic-one-command-grammar.md

## Notes

- from: operator rulings of 2026-12-27 and 2026-12-28; the steward Dream's entry of 2026-12-28 (four conversion Stories)

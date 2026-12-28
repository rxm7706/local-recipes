---
id: 9
type: story
title: "Steward's thirty-nine commands take --format and --json"
parent: epic-one-command-grammar
covers: [UNIFY-CAP-5]
after: [5]
hitl: false
risk: low
flag-exempt: detector-or-gate   # not gated: an added output option on existing commands, their text unchanged; a flag would make it exist on some machines only
---

# Steward's thirty-nine commands take --format and --json

## Description

Steward's commands without both flags (keys, deploy, budget, sync, restore, revoke, track, guards, cutover, ledger-query, load, passport, glass export, quarantine, estate, ci, pages, preflight) each gain `--format text|json`, and steward calls `align_json_options` so each takes `--json`. The JSON is the data the text prints, as one object; the text stays byte-identical. A `--format` that already takes other choices keeps them and gains `json` only where the command can print JSON. Steward's thirty-nine rows leave the known-gaps list.

## Requirements

Verify: a test per converted command: with --json its output parses as one object whose keys are named, and with neither flag its text is byte-identical to before; the station's rows are gone from the known-gaps list and the guild output check passes

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-one-command-grammar/epic-one-command-grammar.md

## Notes

- from: operator rulings of 2026-12-27 and 2026-12-28; the steward Dream's entry of 2026-12-28 (four conversion Stories)

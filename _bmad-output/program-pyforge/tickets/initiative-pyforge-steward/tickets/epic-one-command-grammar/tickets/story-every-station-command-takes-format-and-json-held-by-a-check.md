---
id: 5
type: story
title: "Every station command takes --format and --json, held by a check that starts from the commands that lack them"
parent: epic-one-command-grammar
covers: [UNIFY-CAP-5]
after: [3]
hitl: false
risk: low
flag-exempt: detector-or-gate   # a check over the walked command trees; no station command changes
---

# Every station command takes --format and --json, held by a check that starts from the commands that lack them

## Description

A check over the walked trees: every leaf takes `--format text|json` and `--json`, or is exempt with a reason sentence in one table (output that is another program's stream, an interactive login, a server). The leaves that lack them today are listed in a known-gaps file that only shrinks; each station's conversion Story removes its own rows.

## Requirements

Verify: the guild test passes on today's trees; it fails for a leaf that is neither conforming, exempt nor listed, for a listed leaf that now conforms (the list must shrink), and for an exempt entry with no reason

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-one-command-grammar/epic-one-command-grammar.md

## Notes

- from: operator rulings of 2026-12-27 and 2026-12-28

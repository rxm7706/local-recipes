---
id: 4
type: story
title: "Every station command follows one grammar, held by a check"
parent: epic-one-command-grammar
covers: [UNIFY-CAP-5]
after: [3]
hitl: false
risk: low
flag-exempt: detector-or-gate   # a check over the walked command trees; no station command changes
---

# Every station command follows one grammar, held by a check

## Description

A check over the walked trees: each command is `<station> <verb>` or `<station> <noun> <verb>`, at most three levels below the station, its name kebab-case, with a help line. It codifies what the commands already follow; no command is renamed.

## Requirements

Verify: the guild test passes on today's trees and fails on a fixture tree with a fourth level, a snake_case name, or a command without a help line, naming each

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-one-command-grammar/epic-one-command-grammar.md

## Notes

- from: operator rulings of 2026-12-27 and 2026-12-28

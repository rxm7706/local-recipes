---
id: 3
type: story
title: "The command tree walker lives in core and the parity matrix walks the live trees"
parent: epic-one-command-grammar
covers: [UNIFY-CAP-5]
after: []
hitl: false
risk: medium
flag-exempt: detector-or-gate   # a walker library and the check that reads it; no station command changes
---

# The command tree walker lives in core and the parity matrix walks the live trees

## Description

The research walker becomes `pyforge.core.cli_tree`: it walks one console script in a fresh child process, intercepting the help action at each level for argparse and click alike, and reads a front that prints a fixed listing through one named hook (atlas's verb table). The parity matrix moves from the core meta-tests, where `-e pyforge-core` carries no station, to a test module under `tests/scripts` that `pyforge-guild` runs, and walks every roster station's primary console script there; `PREPARATORY_UNINTROSPECTABLE` ends.

## Requirements

Verify: a unit test walks a fixture argparse CLI and a fixture click CLI and a fixture front with a verb table, and gets each tree; the guild parity test walks all eight stations and reaches each top-level command through `pyforge <station>`, and fails for a roster station whose console script is missing or cannot be walked; `PREPARATORY_UNINTROSPECTABLE` no longer exists in `pyforge.core.dispatch`

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-one-command-grammar/epic-one-command-grammar.md

## Notes

- from: operator rulings of 2026-12-27 (design) and 2026-12-28 (guild tests, the hook, three Stories)

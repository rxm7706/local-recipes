---
id: 4
type: story
title: "a `.devin/skills` link starts the lanes its `.claude/skills` twin starts"
parent: epic-the-estate-s-bmad-packages-come-from-conda-forge
covers: [STEWRD-REQ-85, STEWRD-CAP-191]
after: []
refined: false
hitl: false
risk: low
flag-exempt: no-new-user-surface   # path filters of the workflows that test this repository
---

# a `.devin/skills` link starts the lanes its `.claude/skills` twin starts

## Description

The workflows' path filters name `.devin/skills` wherever they name `.claude/skills`, and steward's filter test holds the two equal.

## Requirements

Verify: `test_skill_path_filters.py` fails on a filter that names `.claude/skills` without its `.devin/skills` twin and passes after; `test_station_tests_trigger_map.py` passes; the local preflight selects the same lanes for a `.devin/skills` link as for its `.claude/skills` twin

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-the-estate-s-bmad-packages-come-from-conda-forge/epic-the-estate-s-bmad-packages-come-from-conda-forge.md
